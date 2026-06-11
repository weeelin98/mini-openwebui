import base64
import hashlib
import hmac
import json
import secrets
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from fastapi import Depends, FastAPI, HTTPException, Request as FastAPIRequest, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel


class AuthRequest(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


class ConversationCreate(BaseModel):
    title: str | None = None


class MessageCreate(BaseModel):
    role: str
    content: str


class ModelSettingsRequest(BaseModel):
    api_base_url: str
    api_key: str | None = None
    model_name: str


DB_PATH = Path(__file__).resolve().parents[1] / "miniopenwebui.sqlite3"
SESSION_COOKIE_NAME = "miniopenwebui_session"
PASSWORD_HASH_ITERATIONS = 260000

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174", "http://127.0.0.1:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


def now_iso():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with get_db() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
            """
        )
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                title TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
            """
        )
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id TEXT PRIMARY KEY,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (conversation_id) REFERENCES conversations (id)
            )
            """
        )
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS model_settings (
                user_id TEXT PRIMARY KEY,
                api_base_url TEXT NOT NULL,
                api_key_local_learning_only TEXT NOT NULL,
                model_name TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
            """
        )
        ensure_column(db, "conversations", "user_id", "TEXT")


def ensure_column(db, table_name, column_name, column_definition):
    columns = db.execute(f"PRAGMA table_info({table_name})").fetchall()
    column_names = [column["name"] for column in columns]

    if column_name not in column_names:
        db.execute(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {column_definition}")


def row_to_dict(row):
    return dict(row)


def user_view(row):
    user = row_to_dict(row)
    user.pop("password_hash", None)
    return user


def clean_username(username):
    return username.strip().lower()


def hash_password(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PASSWORD_HASH_ITERATIONS,
    )

    return "$".join(
        (
            "pbkdf2_sha256",
            str(PASSWORD_HASH_ITERATIONS),
            base64.b64encode(salt).decode("ascii"),
            base64.b64encode(password_hash).decode("ascii"),
        )
    )


def verify_password(password, stored_password_hash):
    try:
        algorithm, iterations, salt_text, hash_text = stored_password_hash.split("$")
    except ValueError:
        return False

    if algorithm != "pbkdf2_sha256":
        return False

    try:
        salt = base64.b64decode(salt_text)
        expected_hash = base64.b64decode(hash_text)
        iteration_count = int(iterations)
    except (ValueError, TypeError):
        return False

    actual_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iteration_count,
    )

    return hmac.compare_digest(actual_hash, expected_hash)


def create_session(user_id):
    session_id = secrets.token_urlsafe(32)

    with get_db() as db:
        db.execute(
            """
            INSERT INTO sessions (id, user_id, created_at)
            VALUES (?, ?, ?)
            """,
            (session_id, user_id, now_iso()),
        )

    return session_id


def set_session_cookie(response, session_id):
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=session_id,
        httponly=True,
        samesite="lax",
        secure=False,
        path="/",
    )


def clear_session_cookie(response):
    response.delete_cookie(key=SESSION_COOKIE_NAME, path="/")


def get_current_user(request: FastAPIRequest):
    session_id = request.cookies.get(SESSION_COOKIE_NAME)

    if not session_id:
        raise HTTPException(status_code=401, detail="Not authenticated")

    with get_db() as db:
        row = db.execute(
            """
            SELECT users.id, users.username, users.created_at
            FROM sessions
            JOIN users ON users.id = sessions.user_id
            WHERE sessions.id = ?
            """,
            (session_id,),
        ).fetchone()

    if not row:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return row_to_dict(row)


def create_conversation_record(user_id, title=None):
    conversation_id = str(uuid.uuid4())
    created_at = now_iso()
    clean_title = title.strip() if title else ""

    if not clean_title:
        clean_title = "New conversation"

    with get_db() as db:
        db.execute(
            """
            INSERT INTO conversations (id, user_id, title, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (conversation_id, user_id, clean_title, created_at),
        )

    return {
        "id": conversation_id,
        "user_id": user_id,
        "title": clean_title,
        "created_at": created_at,
    }


def get_conversation_or_404(conversation_id, user_id):
    with get_db() as db:
        row = db.execute(
            """
            SELECT id, user_id, title, created_at
            FROM conversations
            WHERE id = ? AND user_id = ?
            """,
            (conversation_id, user_id),
        ).fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Conversation not found")

    return row_to_dict(row)


def save_message(conversation_id, user_id, role, content):
    clean_content = content.strip()

    if role not in ("user", "assistant"):
        raise HTTPException(status_code=400, detail="Role must be user or assistant")

    if not clean_content:
        raise HTTPException(status_code=400, detail="Message content is required")

    get_conversation_or_404(conversation_id, user_id)

    message_id = str(uuid.uuid4())
    created_at = now_iso()

    with get_db() as db:
        db.execute(
            """
            INSERT INTO messages (id, conversation_id, role, content, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (message_id, conversation_id, role, clean_content, created_at),
        )

    return {
        "id": message_id,
        "conversation_id": conversation_id,
        "role": role,
        "content": clean_content,
        "created_at": created_at,
    }


def get_model_settings_row(user_id):
    with get_db() as db:
        return db.execute(
            """
            SELECT user_id, api_base_url, api_key_local_learning_only, model_name, updated_at
            FROM model_settings
            WHERE user_id = ?
            """,
            (user_id,),
        ).fetchone()


def model_settings_view(row):
    if not row:
        return {
            "api_base_url": "",
            "model_name": "",
            "api_key_set": False,
            "updated_at": None,
            "local_learning_only": True,
        }

    return {
        "api_base_url": row["api_base_url"],
        "model_name": row["model_name"],
        "api_key_set": bool(row["api_key_local_learning_only"]),
        "updated_at": row["updated_at"],
        "local_learning_only": True,
    }


def save_model_settings(user_id, request):
    existing = get_model_settings_row(user_id)
    api_base_url = request.api_base_url.strip()
    model_name = request.model_name.strip()
    api_key = request.api_key.strip() if request.api_key else ""

    if not api_base_url:
        raise HTTPException(status_code=400, detail="API base URL is required")

    if not model_name:
        raise HTTPException(status_code=400, detail="Model name is required")

    if not api_key and existing:
        api_key = existing["api_key_local_learning_only"]

    if not api_key:
        raise HTTPException(status_code=400, detail="API key is required")

    updated_at = now_iso()

    with get_db() as db:
        db.execute(
            """
            INSERT INTO model_settings (
                user_id,
                api_base_url,
                api_key_local_learning_only,
                model_name,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                api_base_url = excluded.api_base_url,
                api_key_local_learning_only = excluded.api_key_local_learning_only,
                model_name = excluded.model_name,
                updated_at = excluded.updated_at
            """,
            (user_id, api_base_url, api_key, model_name, updated_at),
        )

    return model_settings_view(get_model_settings_row(user_id))


def read_chat_config(user_id):
    row = get_model_settings_row(user_id)

    if not row:
        raise HTTPException(
            status_code=400,
            detail="Model settings are missing. Open Settings and save them first.",
        )

    return (
        row["api_base_url"],
        row["api_key_local_learning_only"],
        row["model_name"],
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/auth/register")
def register(request: AuthRequest, response: Response):
    username = clean_username(request.username)
    password = request.password

    if not username:
        raise HTTPException(status_code=400, detail="Username is required")

    if not password:
        raise HTTPException(status_code=400, detail="Password is required")

    user_id = str(uuid.uuid4())
    created_at = now_iso()

    try:
        with get_db() as db:
            db.execute(
                """
                INSERT INTO users (id, username, password_hash, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (user_id, username, hash_password(password), created_at),
            )
    except sqlite3.IntegrityError as error:
        raise HTTPException(status_code=400, detail="Username is already registered") from error

    session_id = create_session(user_id)
    set_session_cookie(response, session_id)

    return {"id": user_id, "username": username, "created_at": created_at}


@app.post("/api/auth/login")
def login(request: AuthRequest, response: Response):
    username = clean_username(request.username)

    with get_db() as db:
        row = db.execute(
            """
            SELECT id, username, password_hash, created_at
            FROM users
            WHERE username = ?
            """,
            (username,),
        ).fetchone()

    if not row or not verify_password(request.password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    session_id = create_session(row["id"])
    set_session_cookie(response, session_id)

    return user_view(row)


@app.post("/api/auth/logout")
def logout(
    response: Response,
    request: FastAPIRequest,
    current_user=Depends(get_current_user),
):
    session_id = request.cookies.get(SESSION_COOKIE_NAME)

    with get_db() as db:
        db.execute("DELETE FROM sessions WHERE id = ?", (session_id,))

    clear_session_cookie(response)
    return {"status": "ok"}


@app.get("/api/me")
def me(current_user=Depends(get_current_user)):
    return current_user


@app.get("/api/settings/model")
def get_model_settings(current_user=Depends(get_current_user)):
    return model_settings_view(get_model_settings_row(current_user["id"]))


@app.post("/api/settings/model")
def update_model_settings(
    request: ModelSettingsRequest,
    current_user=Depends(get_current_user),
):
    return save_model_settings(current_user["id"], request)


@app.post("/api/settings/model/test")
def test_model_settings(current_user=Depends(get_current_user)):
    base_url, api_key, model = read_chat_config(current_user["id"])
    http_request = build_chat_request(
        base_url,
        api_key,
        model,
        "Reply with OK to confirm the connection works.",
    )

    try:
        with urlopen(http_request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Model settings test failed: {read_error_message(error)}",
        ) from error
    except URLError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Could not reach model provider: {error.reason}",
        ) from error
    except json.JSONDecodeError as error:
        raise HTTPException(
            status_code=502,
            detail="Model provider returned invalid JSON",
        ) from error

    reply = read_reply(data)

    if not reply:
        raise HTTPException(
            status_code=502,
            detail="Model provider response did not include a reply",
        )

    return {"status": "ok", "model": model, "reply": reply}


@app.post("/api/conversations")
def create_conversation(
    request: ConversationCreate | None = None,
    current_user=Depends(get_current_user),
):
    title = request.title if request else None
    return create_conversation_record(current_user["id"], title)


@app.get("/api/conversations")
def list_conversations(current_user=Depends(get_current_user)):
    with get_db() as db:
        rows = db.execute(
            """
            SELECT id, user_id, title, created_at
            FROM conversations
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (current_user["id"],),
        ).fetchall()

    return [row_to_dict(row) for row in rows]


@app.get("/api/conversations/{conversation_id}/messages")
def list_messages(conversation_id: str, current_user=Depends(get_current_user)):
    get_conversation_or_404(conversation_id, current_user["id"])

    with get_db() as db:
        rows = db.execute(
            """
            SELECT id, conversation_id, role, content, created_at
            FROM messages
            WHERE conversation_id = ?
            ORDER BY created_at ASC
            """,
            (conversation_id,),
        ).fetchall()

    return [row_to_dict(row) for row in rows]


@app.post("/api/conversations/{conversation_id}/messages")
def create_message(
    conversation_id: str,
    request: MessageCreate,
    current_user=Depends(get_current_user),
):
    return save_message(conversation_id, current_user["id"], request.role, request.content)


@app.post("/api/chat")
def chat(request: ChatRequest, current_user=Depends(get_current_user)):
    message = request.message.strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message is required")

    if request.conversation_id:
        save_message(request.conversation_id, current_user["id"], "user", message)

    base_url, api_key, model = read_chat_config(current_user["id"])
    http_request = build_chat_request(base_url, api_key, model, message)

    try:
        with urlopen(http_request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Chat completion request failed: {read_error_message(error)}",
        ) from error
    except URLError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Could not reach chat completion API: {error.reason}",
        ) from error
    except json.JSONDecodeError as error:
        raise HTTPException(
            status_code=502,
            detail="Chat completion API returned invalid JSON",
        ) from error

    reply = read_reply(data)

    if not reply:
        raise HTTPException(
            status_code=502,
            detail="Chat completion API response did not include a reply",
        )

    if request.conversation_id:
        save_message(request.conversation_id, current_user["id"], "assistant", reply)

    return {"reply": reply}


@app.post("/api/chat/stream")
def chat_stream(request: ChatRequest, current_user=Depends(get_current_user)):
    message = request.message.strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message is required")

    if request.conversation_id:
        save_message(request.conversation_id, current_user["id"], "user", message)

    base_url, api_key, model = read_chat_config(current_user["id"])
    http_request = build_chat_request(base_url, api_key, model, message, stream=True)

    try:
        response = urlopen(http_request, timeout=60)
    except HTTPError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Streaming chat request failed: {read_error_message(error)}",
        ) from error
    except URLError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Could not reach streaming chat API: {error.reason}",
        ) from error

    return StreamingResponse(
        stream_and_save_chat_chunks(response, request.conversation_id, current_user["id"]),
        media_type="text/plain",
    )

def build_chat_request(base_url, api_key, model, message, stream=False):
    completion_url = f"{base_url.rstrip('/')}/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": message}],
        "stream": stream,
    }

    return Request(
        completion_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )


def read_error_message(error: HTTPError):
    try:
        data = json.loads(error.read().decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return f"HTTP {error.code}"

    if isinstance(data, dict):
        api_error = data.get("error")

        if isinstance(api_error, dict) and api_error.get("message"):
            return api_error["message"]

    return f"HTTP {error.code}"


def read_reply(data):
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        return ""


def stream_chat_chunks(response):
    try:
        for raw_line in response:
            line = raw_line.decode("utf-8").strip()

            if not line.startswith("data: "):
                continue

            event_data = line.removeprefix("data: ").strip()

            if event_data == "[DONE]":
                break

            try:
                chunk = json.loads(event_data)
            except json.JSONDecodeError:
                continue

            content = read_stream_content(chunk)

            if content:
                yield content
    finally:
        response.close()


def stream_and_save_chat_chunks(response, conversation_id, user_id):
    chunks = []

    for chunk in stream_chat_chunks(response):
        chunks.append(chunk)
        yield chunk

    if conversation_id and chunks:
        save_message(conversation_id, user_id, "assistant", "".join(chunks))


def read_stream_content(data):
    try:
        return data["choices"][0]["delta"].get("content") or ""
    except (KeyError, IndexError, TypeError):
        return ""


init_db()

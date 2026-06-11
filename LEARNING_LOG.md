# Learning Log

This file records what was learned, what changed, and what should be reviewed later.

## 2026-06-09 - Stage 0 Started

### What Happened

- Created the initial learning documentation files.
- Confirmed that this thread is rooted at `C:\OpenWebui\minopenwebui`.
- Noted that the user message named `C:\OpenWebui\miniopenwebui`, but that folder was not present under `C:\OpenWebui`.
- No app code was implemented.

### What Was Learned

- The rebuild will proceed in small stages.
- Future stages must include explanation, implementation, commands, expected output, verification, commit suggestion, and comprehension questions.
- Official Open WebUI will be used as a comparison reference rather than copied wholesale.

### Open Questions

1. Should the learning folder remain `minopenwebui`, or should it be renamed to `miniopenwebui` before app code begins?
2. Should Stage 1 create separate `frontend` and `backend` folders, or use another layout?
3. Should early chat responses be mocked before connecting to any real model provider?

### Suggested Commit Message

```text
Add initial learning documentation
```

## 2026-06-09 - Stage 1 Completed

### What Happened

- Created `backend/app/main.py`.
- Created `backend/requirements.txt`.
- Implemented only `GET /health`.
- The route returns exactly `{"status": "ok"}`.
- Used only FastAPI and uvicorn for backend dependencies.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- A FastAPI app is the central API object that routes attach to.
- A route connects an HTTP method and URL path to a Python function.
- uvicorn runs the FastAPI app locally.
- Returning a Python dictionary from a FastAPI route becomes a JSON response.

### What Was Intentionally Not Built

- Chat
- Frontend
- Database
- Authentication
- Model providers
- Streaming

### Commands For Manual Verification

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8081
```

In a second PowerShell window:

```powershell
Invoke-RestMethod http://127.0.0.1:8081/health
```

### Expected Output

```json
{"status":"ok"}
```

### Suggested Commit Message

```text
Add minimal FastAPI health endpoint
```

## 2026-06-09 - Stage 2 Completed

### What Happened

- Created the `frontend` directory.
- Created a minimal SvelteKit project structure.
- Implemented a single home page at `frontend/src/routes/+page.svelte`.
- Displayed `Mini Open WebUI`.
- Displayed `Stage 2 frontend is running`.
- Installed SvelteKit dependencies and generated `frontend/package-lock.json`.
- Verified the production build.
- Verified the page over HTTP on port `5174`.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- SvelteKit provides the structure for a frontend app.
- SvelteKit routes come from files inside `src/routes`.
- A `.svelte` component can hold markup and styles for a page.
- The dev server runs the frontend locally while you edit.

### What Was Intentionally Not Built

- Backend calls
- Tailwind
- Authentication
- Chat
- Database
- Model/provider UI

### Commands For Manual Verification

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://127.0.0.1:5174
```

### Expected Output

```text
Mini Open WebUI
Stage 2 frontend is running
```

### Actual Verification

```text
npm.cmd install
npm.cmd run build
StatusCode=200
ContainsTitle=True
ContainsStageText=True
```

### Suggested Commit Message

```text
Add minimal SvelteKit frontend
```

## 2026-06-09 - Stage 3 Completed

### What Happened

- Added minimal CORS configuration to the FastAPI backend.
- Kept `GET /health` returning exactly `{"status": "ok"}`.
- Updated the SvelteKit home page to call `GET http://localhost:8081/health`.
- Added loading state text.
- Added error state text.
- Added success display for the backend status.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- An HTTP request lets the frontend ask the backend for data.
- `fetch` is the browser API used to make that request.
- CORS is needed because the frontend and backend use different origins.
- Loading and error states make request behavior visible.

### What Was Intentionally Not Built

- Chat
- Database
- Authentication
- Model/provider calls
- Streaming

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

```text
Backend status: ok
```

### Actual Verification

```text
python -m py_compile backend\app\main.py
npm.cmd run build
BackendStatus=ok
CorsOrigin=http://localhost:5174
FrontendStatusCode=200
ContainsTitle=True
ContainsStageText=True
```

Browser-rendered JavaScript was not visually inspected in this environment because no Browser tool or headless browser executable was available. The source was verified to contain:

```text
fetch('http://localhost:8081/health')
Checking backend...
Backend error: {error}
Backend status: {backendStatus}
```

### Suggested Commit Message

```text
Connect frontend to backend health endpoint
```

## 2026-06-09 - Stage 4 Completed

### What Happened

- Added `POST /api/chat` to the FastAPI backend.
- Accepted request body `{"message": string}`.
- Returned response body `{"reply": "Echo: <message>"}`.
- Added simple validation for empty messages.
- Updated CORS to allow `POST`.
- Added in-memory message history to the frontend.
- Added a text input and Send button.
- Sent chat messages from the frontend to the backend.
- Displayed the user message and assistant echo reply.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- `GET` reads data, while `POST` sends data for processing.
- A request body carries JSON from the frontend to the backend.
- A response body carries JSON from the backend back to the frontend.
- Frontend state controls the message history shown on the page.
- Fake chat is useful because it proves the chat flow before adding a real model.

### What Was Intentionally Not Built

- Real model integration
- Database persistence
- Authentication
- Streaming
- Chat sessions
- Model selection

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

Typing `hello` and clicking Send should show:

```text
You: hello
Assistant: Echo: hello
```

Backend-only check:

```powershell
Invoke-RestMethod `
  -Method Post `
  -Uri http://localhost:8081/api/chat `
  -ContentType application/json `
  -Body '{"message":"hello"}'
```

Expected backend-only response:

```json
{"reply":"Echo: hello"}
```

### Actual Verification

```text
npm.cmd run build
{"reply": "Echo: hello"}
POST_ALLOWED=True
HTTPException:400:Message is required
```

### Suggested Commit Message

```text
Add fake chat endpoint and UI
```

## 2026-06-10 - Stage 5 Completed

### What Happened

- Kept `POST /api/chat`.
- Replaced fake echo replies with a real OpenAI-compatible chat completion request.
- Read `OPENAI_API_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL`.
- Avoided hard-coded secrets.
- Used Python standard-library HTTP utilities instead of adding a client dependency.
- Returned `{"reply": "..."}` to the frontend.
- Kept the same basic frontend chat UI.
- Preserved frontend sending and error states.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- An OpenAI-compatible API follows the same basic chat completions request and response shape.
- The API base URL controls which provider endpoint the backend calls.
- The API key is a secret credential and should not be committed to source code.
- The model name tells the provider which model should answer.
- Environment variables keep secrets and deployment-specific settings outside the code.

### What Was Intentionally Not Built

- Streaming
- Database persistence
- Authentication
- Multiple provider support
- Model listing
- Conversation persistence

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
$env:OPENAI_API_BASE_URL = "https://api.openai.com/v1"
$env:OPENAI_API_KEY = "YOUR_API_KEY_HERE"
$env:OPENAI_MODEL = "YOUR_MODEL_NAME"
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

- Your message appears immediately.
- The UI shows `Sending...` and `Waiting for assistant...`.
- The assistant reply appears after the configured provider responds.
- Missing env vars appear as a clear chat error.

### Actual Verification

```text
npm.cmd run build
MissingEnv=500:Missing environment variables: OPENAI_API_BASE_URL, OPENAI_API_KEY, OPENAI_MODEL
{"reply": "Mock provider reply"}
ProviderUrl=https://example.test/v1/chat/completions
ProviderModel=fake-model
ProviderMessage=hello
Timeout=60
```

### Suggested Commit Message

```text
Call OpenAI-compatible chat completions
```

## 2026-06-10 - Stage 6 Completed

### What Happened

- Added `POST /api/chat/stream`.
- Kept non-streaming `POST /api/chat` as fallback.
- Sent `stream: true` to the OpenAI-compatible chat completions endpoint.
- Parsed provider SSE-style `data:` events.
- Extracted `choices[0].delta.content` chunks.
- Forwarded text chunks to the frontend as a plain text stream.
- Added a minimal `Streaming mode` checkbox.
- Used frontend `fetch` plus `ReadableStream`.
- Displayed assistant text as chunks arrive.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- Streaming improves chat UX by showing output before the full response is complete.
- A chunk is one small piece of generated output.
- Normal HTTP responses return one complete body, while streaming responses send pieces over time.
- Provider streams may use SSE-style `data:` events, while the browser frontend can read the backend stream with `fetch` and `ReadableStream`.
- This maps conceptually to Open WebUI's progressive assistant response display, but without advanced production features.

### What Was Intentionally Not Built

- Database persistence
- Authentication
- Markdown rendering
- Multiple provider support
- Stream cancellation
- Token usage display

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
$env:OPENAI_API_BASE_URL = "https://api.openai.com/v1"
$env:OPENAI_API_KEY = "YOUR_API_KEY_HERE"
$env:OPENAI_MODEL = "YOUR_MODEL_NAME"
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

- `Streaming mode` is checked by default.
- Sending a message shows `Streaming assistant...`.
- The assistant message appears chunk by chunk.
- Turning off `Streaming mode` uses the old non-streaming fallback.

### Actual Verification

```text
npm.cmd run build
ProviderUrl=https://example.test/v1/chat/completions
StreamFlag=True
Chunks=['Hel', 'lo']
Joined=Hello
Closed=True
```

### Suggested Commit Message

```text
Add streaming chat responses
```

## 2026-06-10 - Stage 7 Completed

### What Happened

- Added SQLite database initialization.
- Added a `conversations` table.
- Added a `messages` table.
- Added `POST /api/conversations`.
- Added `GET /api/conversations`.
- Added `GET /api/conversations/{id}/messages`.
- Added `POST /api/conversations/{id}/messages`.
- Saved user and assistant messages during chat when `conversation_id` is provided.
- Added a frontend conversation list.
- Added new conversation creation.
- Loaded messages when selecting a conversation.
- Sent `conversation_id` from the frontend during chat.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- Chat apps need persistence so conversations survive refreshes.
- SQLite stores structured data in a local file without a separate database server.
- A table stores rows of one kind of data.
- Conversations and messages are separate because one conversation has many messages.
- `role=user` and `role=assistant` identify who produced each message.

### What Was Intentionally Not Built

- Authentication
- RAG
- Multi-user support
- Full migration framework
- File storage
- Message metadata beyond role/content/time

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
$env:OPENAI_API_BASE_URL = "https://api.openai.com/v1"
$env:OPENAI_API_KEY = "YOUR_API_KEY_HERE"
$env:OPENAI_MODEL = "YOUR_MODEL_NAME"
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Database File Location

```text
C:\OpenWebui\minopenwebui\backend\miniopenwebui.sqlite3
```

### Expected Output

- Click `New` to create a conversation.
- Send a message.
- The user message and assistant reply appear in the selected conversation.
- Refresh the page.
- The conversation remains in the list.
- Selecting it reloads the saved messages.

### Actual Verification

```text
npm.cmd run build
DefaultTitle=New conversation
Tables=conversations,messages
ConversationTitle=Verification
SavedRoles=user,assistant
SavedContents=hello|hi there
ChatReply=Mock reply
ChatSaved=user:persist me|assistant:Mock reply
StreamChunks=Hello
StreamSaved=assistant:Hello
```

### Suggested Commit Message

```text
Add SQLite conversation persistence
```

## 2026-06-11 - Stage 8 Completed

### What Happened

- Added a `users` table.
- Added a `sessions` table.
- Added password hashing with Python standard-library PBKDF2.
- Added `POST /api/auth/register`.
- Added `POST /api/auth/login`.
- Added `POST /api/auth/logout`.
- Added `GET /api/me`.
- Set an HttpOnly session cookie after register/login.
- Allowed frontend requests to include credentials through CORS.
- Added `user_id` ownership to conversations.
- Required authentication before listing, creating, or reading conversations.
- Blocked users from reading another user's conversation messages.
- Added a minimal login/register UI.
- Showed the current username after login.
- Hid the chat UI until a user is logged in.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- Password hashing lets the backend verify a password without storing the original password.
- Plaintext passwords are dangerous because a copied database would expose real credentials.
- An opaque session cookie keeps the session secret out of frontend JavaScript.
- `/api/me` lets the frontend restore auth state after refresh.
- Authentication answers "who are you?", while authorization answers "are you allowed to access this?"

### What Was Intentionally Not Built

- OAuth
- Admin roles
- Email verification
- Password reset
- Open WebUI's full auth system
- Session expiration
- JWT handling

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
$env:OPENAI_API_BASE_URL = "https://api.openai.com/v1"
$env:OPENAI_API_KEY = "YOUR_API_KEY_HERE"
$env:OPENAI_MODEL = "YOUR_MODEL_NAME"
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

- Logged-out users see login/register controls.
- Logged-in users see `Signed in as <username>`.
- Chat is hidden until login succeeds.
- Alice can create and see Alice's conversations.
- Bob cannot see Alice's conversations.
- Logging out returns the UI to the auth screen.

### Actual Verification

```text
npm.cmd run build
AnonymousConversationsStatus=401
AliceUsername=alice
AliceMe=alice
AliceConversationCount=1
AliceMessageCount=1
BobUsername=bob
BobConversationCount=0
BobCannotReadAliceConversation=404
CorsCredentials=true
AliceMeAfterLogout=401
PasswordStoredAsHash=True
```

### Suggested Commit Message

```text
Add minimal user authentication
```

## 2026-06-11 - Stage 9 Completed

### What Happened

- Added a `model_settings` table.
- Stored model settings per logged-in user.
- Stored API keys in a clearly named `api_key_local_learning_only` column.
- Added `GET /api/settings/model`.
- Added `POST /api/settings/model`.
- Added `POST /api/settings/model/test`.
- Updated normal chat to use saved settings.
- Updated streaming chat to use saved settings.
- Removed the need to set `OPENAI_API_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in PowerShell for normal use.
- Added a frontend Settings view.
- Added fields for API Base URL, API Key, and Model Name.
- Added Save and Test connection buttons.
- Kept saved API keys out of frontend responses.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- A provider is the service that actually runs the model.
- Model config is the set of values needed to call that provider.
- API keys need careful handling because they can spend money or access account resources.
- DB-stored settings are easier to reuse than PowerShell environment variables.
- Official Open WebUI's provider/settings system is much more complete than this learning version.

### What Was Intentionally Not Built

- Multiple provider profiles
- Provider-specific configuration pages
- Model list syncing
- Admin-level shared provider settings
- Production-grade secret storage
- Key encryption
- Usage or billing display

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Expected Output

- Log in or register.
- Open `Settings`.
- Save API Base URL, API Key, and Model Name.
- Click `Test connection`.
- See a success message when the provider responds.
- Open `Chat`.
- Send a message and receive a response using the saved settings.

### Actual Verification

```text
npm.cmd run build
SettingsSaved=True
ApiKeyReturned=False
TestStatus=ok
TestModel=demo-model
ChatReply=OK
ProviderUrl=https://provider.example/v1/chat/completions
ProviderModel=demo-model
ProviderKey=Bearer secret-key
BlankKeyKeepsExisting=True
UpdatedBaseUrl=https://provider.example/v2
UpdatedModel=updated-model
MissingSettings=400:Model settings are missing. Open Settings and save them first.
```

### Suggested Commit Message

```text
Add minimal model settings page
```

## 2026-06-11 - Stage 10 Completed

### What Happened

- Added a `documents` table.
- Added a `document_chunks` table.
- Added `.txt` document upload through `POST /api/documents`.
- Added uploaded document listing through `GET /api/documents`.
- Added keyword chunk search through `POST /api/rag/search`.
- Split uploaded text into word-based chunks.
- Retrieved top matching chunks during normal chat.
- Retrieved top matching chunks during streaming chat.
- Injected retrieved chunks into the model prompt.
- Returned retrieved chunks from non-streaming chat.
- Added retrieved chunk IDs to streaming response headers.
- Added a frontend `Docs` view.
- Added `.txt` file selection and upload.
- Displayed uploaded documents and chunk counts.
- Displayed retrieved chunks for the latest chat response.
- Updated `PROGRESS.md` and `PARITY_CHECK.md`.

### What Was Learned

- RAG means retrieving relevant document context before generation.
- The retrieve step finds relevant chunks.
- The augment step adds those chunks to the prompt.
- The generate step asks the model to answer with the augmented prompt.
- Keyword search is useful for learning, but it only matches literal words.

### What Was Intentionally Not Built

- Embeddings
- Vector databases
- PDF support
- Web search
- Semantic search
- File deletion
- Advanced ranking
- Full Open WebUI document handling

### Commands For Manual Verification

Backend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m uvicorn app.main:app --app-dir backend --host localhost --port 8081
```

Frontend PowerShell window:

```powershell
cd C:\OpenWebui\minopenwebui\frontend
npm.cmd install
npm.cmd run dev
```

Then open:

```text
http://localhost:5174
```

### Sample TXT Document

Save this as `luma-notes.txt`:

```text
The Luma project uses SQLite as its database for local learning.
It stores conversations, messages, documents, and document chunks.
The support contact is docs@example.test.
The theme color mentioned in this document is teal.
```

### Expected Output

- Log in or register.
- Save model settings if needed.
- Open `Docs`.
- Upload `luma-notes.txt`.
- Open `Chat`.
- Ask `What database does Luma use?`
- The assistant should answer from the uploaded document.
- The page should show the retrieved chunk from `luma-notes.txt`.

### Actual Verification

```text
npm.cmd run build
DocumentFilename=luma-notes.txt
DocumentChunkCount=1
DocumentListCount=1
SearchCount=1
TopChunkFilename=luma-notes.txt
TopChunkMentionsSQLite=True
RejectsNonTxt=400:Only .txt files are supported
ChatReply=The Luma project uses SQLite as its database. [Chunk 1]
ChatReturnedChunks=1
PromptHasContext=True
PromptHasSQLite=True
PromptHasQuestion=True
```

### Suggested Commit Message

```text
Add simple keyword RAG
```

## 2026-06-11 - Stage 12 Teaching Review Completed

### What Happened

- Reviewed the mini project as a learning project.
- Did not add features.
- Did not modify backend or frontend application code.
- Re-read `LEARNING_RULES.md`.
- Reviewed the current backend, frontend, dependencies, architecture notes, learning log, and parity notes.
- Added a Stage 12 teaching code review to `ARCHITECTURE_NOTES.md`.
- Updated `PARITY_CHECK.md` with a Stage 12 parity review.

### What Was Learned

- The project now has the core shape of a simplified Open WebUI: auth, conversations, model settings, chat, streaming, and simple RAG.
- The biggest learning value so far is that the full chat product flow is visible end to end.
- The biggest maintainability issue is that the backend is now one large file with many logical modules inside it.
- The frontend has the same pattern: one page is easy to study, but it now contains many independent UI responsibilities.
- The next best learning step is refactoring existing behavior, not adding more product features.

### Architecture Review Summary

- Frontend: SvelteKit single page at `frontend/src/routes/+page.svelte`.
- Backend: FastAPI single module at `backend/app/main.py`.
- Database: local SQLite file at `backend/miniopenwebui.sqlite3`.
- Provider integration: one saved OpenAI-compatible provider config per user.
- RAG: `.txt` upload, word chunking, keyword search, prompt injection, and displayed chunks.

### Security Weaknesses Reviewed

- API keys are stored in plaintext for local learning.
- Sessions do not expire.
- Cookies are not marked `secure` because local development uses HTTP.
- There is no rate limiting, CSRF token, password policy, role system, or production secret management.
- Uploaded document content can influence prompts.
- Retrieved private chunks are sent to the configured model provider.

### Suggested Refactor Direction

1. Split backend concerns into modules.
2. Split frontend UI into components.
3. Add a tiny database migration pattern.
4. Add response models and focused tests.
5. Upgrade streaming parsing only after the plain-text streaming flow is fully understood.

### Manual Verification

No runtime verification was needed because this stage changed documentation only.

The intended verification command is:

```powershell
git diff --name-only
```

Expected changed files:

```text
ARCHITECTURE_NOTES.md
LEARNING_LOG.md
PARITY_CHECK.md
```

### Suggested Commit Message

```text
Add teaching review and architecture recap
```

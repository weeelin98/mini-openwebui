# Progress

This file tracks the learning rebuild by stage. Each stage should be completed, verified, and committed before starting the next one.

## Current Status

Current stage: Stage 11 - Parity Review

## Stages

| Stage | Name | Status | Goal |
| --- | --- | --- | --- |
| 0 | Learning Workspace Setup | Complete | Create learning rules, progress tracking, parity checklist, log, and architecture notes. |
| 1 | Smallest FastAPI Backend | Complete | Create a minimal FastAPI backend with `GET /health`. |
| 2 | Frontend Hello World | Complete | Create the smallest SvelteKit app and verify it runs locally. |
| 3 | Frontend Calls Backend | Complete | Connect SvelteKit to FastAPI with the health endpoint. |
| 4 | Fake Chat | Complete | Add `POST /api/chat` and a minimal in-memory frontend chat UI. |
| 5 | OpenAI-Compatible Chat Completion | Complete | Replace fake echo chat with one real OpenAI-compatible chat completion call. |
| 6 | Streaming Basics | Complete | Add a minimal streaming chat response path. |
| 7 | SQLite Persistence | Complete | Save conversations and messages so chat survives refresh. |
| 8 | Minimal User Authentication | Complete | Add local users, sessions, login/logout, and per-user conversations. |
| 9 | Model Settings Page | Complete | Save API base URL, API key, and model name in local SQLite settings. |
| 10 | Simplest RAG | Complete | Upload `.txt`, chunk text, keyword search chunks, and inject matching context into chat. |
| 11 | Parity Review | Not started | Compare the mini app against selected official Open WebUI features. |

## Stage 0 Checklist

- [x] Create `LEARNING_RULES.md`
- [x] Create `PROGRESS.md`
- [x] Create `PARITY_CHECK.md`
- [x] Create `LEARNING_LOG.md`
- [x] Create `ARCHITECTURE_NOTES.md`
- [x] Confirm no app code has been implemented
- [x] Suggest a commit message

## Stage 1 - Smallest FastAPI Backend

### Concept Explanation

- FastAPI app: the Python object that owns the API.
- Route: a method and path connected to a Python function.
- uvicorn: the local server that runs the FastAPI app.
- JSON response: structured data returned to the client.

### Files To Modify

- `backend/app/main.py`
- `backend/requirements.txt`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Created a FastAPI app.
- Added only `GET /health`.
- Returned exactly `{"status": "ok"}`.
- Added only `fastapi` and `uvicorn` to backend requirements.

### Exact Commands To Run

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

From uvicorn:

```text
Uvicorn running on http://127.0.0.1:8081
```

From `Invoke-RestMethod`:

```text
status
------
ok
```

The raw JSON response is:

```json
{"status":"ok"}
```

### Manual Verification Checklist

- [x] `backend/app/main.py` exists.
- [x] `backend/requirements.txt` exists.
- [x] Only `GET /health` was implemented.
- [x] No chat endpoint was implemented.
- [x] No frontend was implemented.
- [x] No database was implemented.
- [x] No authentication was implemented.
- [ ] Run the server on port `8081`.
- [ ] Visit or request `http://127.0.0.1:8081/health`.
- [ ] Confirm the response contains exactly `{"status": "ok"}`.

### Git Commit Message Suggestion

```text
Add minimal FastAPI health endpoint
```

### Comprehension Questions

1. What object does uvicorn run in `app.main:app`?
2. Why does `GET /health` use a route decorator?
3. Why is `{"status": "ok"}` considered a JSON response?

## Stage 2 - Frontend Hello World

### Concept Explanation

- SvelteKit: the frontend application framework that uses Svelte components and Vite tooling.
- Route: a URL page created from files under `src/routes`.
- Component: a `.svelte` file that can contain markup, behavior, and styles.
- Dev server: the local server that serves the frontend while you edit and learn.

### Files To Modify

- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/.gitignore`
- `frontend/svelte.config.js`
- `frontend/vite.config.js`
- `frontend/src/app.html`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Created a `frontend` directory.
- Added a minimal SvelteKit app.
- Implemented a single home page.
- Displayed `Mini Open WebUI`.
- Displayed `Stage 2 frontend is running`.
- Configured the dev script to use port `5174`.
- Installed SvelteKit dependencies.
- Verified the page over HTTP on port `5174`.

### Exact Commands To Run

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

From the dev server:

```text
Local: http://127.0.0.1:5174/
```

On the page:

```text
Mini Open WebUI
Stage 2 frontend is running
```

Build verification:

```text
vite v8.0.16 building
done
```

HTTP verification:

```text
StatusCode=200
ContainsTitle=True
ContainsStageText=True
```

### Manual Verification Checklist

- [x] `frontend` directory exists.
- [x] A SvelteKit home route exists at `frontend/src/routes/+page.svelte`.
- [x] The page displays `Mini Open WebUI`.
- [x] The page displays `Stage 2 frontend is running`.
- [x] No backend call was added.
- [x] Tailwind was not added.
- [x] Authentication was not added.
- [x] Chat was not added.
- [x] Run the frontend dev server on port `5174`.
- [x] Request `http://127.0.0.1:5174`.
- [x] Confirm the response contains the two required lines.
- [ ] Open `http://127.0.0.1:5174` in a browser for visual inspection.

### Git Commit Message Suggestion

```text
Add minimal SvelteKit frontend
```

### Comprehension Questions

1. What file creates the home page route in this SvelteKit app?
2. Why does the frontend dev server use port `5174` in this project?
3. What is the difference between a Svelte component and a SvelteKit route?

## Stage 3 - Frontend Calls Backend

### Concept Explanation

- HTTP request: the frontend asks another server for data using a URL and method.
- `fetch`: the browser API used by the Svelte page to make the HTTP request.
- CORS: a browser safety rule that requires the backend to allow requests from the frontend origin.
- Loading/error state: page state that tells the user whether the request is in progress or failed.

### Files To Modify

- `backend/app/main.py`
- `frontend/package.json`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added the smallest backend CORS configuration for the frontend origin.
- Kept `GET /health` returning exactly `{"status": "ok"}`.
- Updated the SvelteKit home page to call `GET http://localhost:8081/health`.
- Displayed loading text while the request is running.
- Displayed an error message if the request fails.
- Displayed the backend status when the request succeeds.

### Exact Commands To Run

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

Backend terminal:

```text
Uvicorn running on http://localhost:8081
```

Frontend terminal:

```text
Local: http://localhost:5174/
```

On the page while loading:

```text
Checking backend...
```

On the page after success:

```text
Backend status: ok
```

If the backend is not running:

```text
Backend error: ...
```

Actual verification:

```text
BackendStatus=ok
CorsOrigin=http://localhost:5174
FrontendStatusCode=200
ContainsTitle=True
ContainsStageText=True
```

Source verification:

```text
fetch('http://localhost:8081/health')
Checking backend...
Backend error: {error}
Backend status: {backendStatus}
```

### Manual Verification Checklist

- [x] Frontend calls `GET http://localhost:8081/health`.
- [x] Backend allows the frontend origin through CORS.
- [x] Page has a loading state.
- [x] Page has an error state.
- [x] Page displays the backend status.
- [x] No chat was implemented.
- [x] No database was added.
- [x] No authentication was added.
- [x] Run the backend on port `8081`.
- [x] Run the frontend on port `5174`.
- [x] Request `http://localhost:5174`.
- [ ] Open `http://localhost:5174` in a browser.
- [ ] Confirm the browser-rendered page displays `Backend status: ok`.

### Git Commit Message Suggestion

```text
Connect frontend to backend health endpoint
```

### Comprehension Questions

1. Why does the browser need CORS permission for `localhost:5174` to call `localhost:8081`?
2. What does `fetch('http://localhost:8081/health')` return before you call `.json()`?
3. Why is it useful to show loading and error states for even a tiny health check?

## Stage 4 - Fake Chat

### Concept Explanation

- `GET` vs `POST`: `GET` reads data, while `POST` sends data for the backend to process.
- Request body: the JSON sent from the frontend to the backend.
- Response body: the JSON returned from the backend to the frontend.
- Frontend state: in-memory values that control what the page displays.
- Fake chat usefulness: it teaches the full chat request flow before adding a real model, credentials, streaming, cost, and provider-specific behavior.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added `POST /api/chat`.
- Accepted request body `{"message": string}`.
- Returned response body `{"reply": "Echo: <message>"}`.
- Validated empty messages with a simple backend error.
- Updated CORS to allow `POST`.
- Added in-memory frontend message history.
- Added a text input and Send button.
- Sent chat messages to the backend with `fetch`.
- Displayed both user messages and assistant replies.

### Exact Commands To Run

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

Optional backend-only check:

```powershell
Invoke-RestMethod `
  -Method Post `
  -Uri http://localhost:8081/api/chat `
  -ContentType application/json `
  -Body '{"message":"hello"}'
```

### Expected Output

Backend-only check:

```text
reply
-----
Echo: hello
```

Expected UI behavior:

- The page shows `Stage 4 fake chat is running`.
- The backend health section still shows `Backend status: ok`.
- The chat section starts with `No messages yet.`
- Typing `hello` and clicking Send adds `You: hello`.
- The backend replies with `Assistant: Echo: hello`.
- Sending an empty message shows a simple chat error.
- Refreshing the page clears the message history because it is only stored in memory.

Actual verification:

```text
npm.cmd run build
{"reply": "Echo: hello"}
POST_ALLOWED=True
HTTPException:400:Message is required
```

### Manual Verification Checklist

- [x] Backend has `POST /api/chat`.
- [x] Backend accepts `{"message": string}`.
- [x] Backend returns `{"reply": "Echo: <message>"}` for non-empty messages.
- [x] Backend rejects empty messages.
- [x] CORS allows `POST` from the frontend.
- [x] Frontend has in-memory message history.
- [x] Frontend has text input and Send button.
- [x] Frontend calls `POST http://localhost:8081/api/chat`.
- [x] Frontend displays user message and assistant reply.
- [x] Frontend build passes.
- [x] Backend fake chat returns `Echo: hello` in direct verification.
- [x] Backend empty-message validation returns HTTP 400 in direct verification.
- [x] No real model was added.
- [x] No database was added.
- [x] No authentication was added.
- [x] No streaming was added.
- [ ] Run both servers.
- [ ] Send a non-empty message in the UI.
- [ ] Confirm the assistant reply is `Echo: <message>`.
- [ ] Try sending an empty message and confirm an error appears.

### Git Commit Message Suggestion

```text
Add fake chat endpoint and UI
```

### Comprehension Questions

1. Why does fake chat use `POST` instead of `GET`?
2. What JSON does the frontend send to `POST /api/chat`?
3. Why does refreshing the page clear the fake chat history?

## Stage 5 - OpenAI-Compatible Chat Completion

### Concept Explanation

- OpenAI-compatible API: an API that follows the same basic chat completions shape as OpenAI's `POST /chat/completions`.
- API base URL: the root API URL before the endpoint path, such as `https://api.openai.com/v1`.
- API key: the secret credential sent to the provider so the backend can make authorized requests.
- Model name: the provider-specific model identifier sent in the request body.
- Environment variables: a way to provide secrets and configuration outside source code so they are not committed to git.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Kept `POST /api/chat`.
- Replaced fake `Echo: <message>` with a chat completions HTTP request.
- Read `OPENAI_API_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL`.
- Added clear missing-environment-variable errors.
- Used Python standard-library HTTP utilities.
- Returned `{"reply": "..."}` to the frontend.
- Kept the existing frontend chat UI.
- Preserved frontend sending and error states.

### Exact Commands To Run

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

Compatible provider note:

```powershell
$env:OPENAI_API_BASE_URL = "YOUR_COMPATIBLE_PROVIDER_BASE_URL"
$env:OPENAI_API_KEY = "YOUR_PROVIDER_API_KEY"
$env:OPENAI_MODEL = "YOUR_PROVIDER_MODEL"
```

### Expected Output

Expected UI behavior:

- The page shows `Stage 5 real chat completion is running`.
- The backend health section still shows `Backend status: ok`.
- Typing a message and clicking Send shows your user message immediately.
- The Send button changes to `Sending...`.
- The page shows `Waiting for assistant...` while the backend waits for the provider.
- The assistant reply appears when the provider responds.
- If an environment variable is missing, the frontend shows a `Chat error: Missing environment variables: ...` message.

Actual verification:

```text
npm.cmd run build
MissingEnv=500:Missing environment variables: OPENAI_API_BASE_URL, OPENAI_API_KEY, OPENAI_MODEL
{"reply": "Mock provider reply"}
ProviderUrl=https://example.test/v1/chat/completions
ProviderModel=fake-model
ProviderMessage=hello
Timeout=60
```

### Manual Verification Checklist

- [x] Backend keeps `POST /api/chat`.
- [x] Backend reads `OPENAI_API_BASE_URL`.
- [x] Backend reads `OPENAI_API_KEY`.
- [x] Backend reads `OPENAI_MODEL`.
- [x] Backend does not hard-code secrets.
- [x] Backend sends a chat completion request.
- [x] Backend returns `{"reply": "..."}` to the frontend.
- [x] Backend reports missing environment variables clearly.
- [x] Backend mocked provider call returns `{"reply": "Mock provider reply"}`.
- [x] Backend appends `/chat/completions` to the configured base URL.
- [x] Frontend keeps the same basic chat UI.
- [x] Frontend shows a loading state while waiting.
- [x] Frontend shows backend errors.
- [x] No streaming was implemented.
- [x] No database was added.
- [x] No authentication was added.
- [x] No multiple-provider abstraction was added.
- [ ] Run both servers with real environment variables.
- [ ] Send a message in the UI.
- [ ] Confirm the assistant reply comes from the configured model.
- [ ] Temporarily remove one env var and confirm the frontend shows the missing-variable error.

### Git Commit Message Suggestion

```text
Call OpenAI-compatible chat completions
```

### Comprehension Questions

1. Why does `OPENAI_API_KEY` belong in an environment variable instead of source code?
2. What endpoint path does the backend append to `OPENAI_API_BASE_URL`?
3. Why does the backend still return `{"reply": "..."}` instead of passing the full provider response to the frontend?

## Stage 6 - Streaming Basics

### Concept Explanation

- Why streaming matters: users see the assistant response begin quickly instead of waiting for the full model response.
- Chunk: one small piece of the assistant response sent while the model is still generating.
- Normal HTTP response vs streaming response: a normal response returns one complete body, while a streaming response stays open and sends pieces over time.
- SSE vs fetch `ReadableStream`: provider streams usually use SSE-style `data:` events, but the frontend uses `fetch` plus `ReadableStream` because this chat request needs a `POST` body.
- Open WebUI concept mapping: this is the same broad idea as Open WebUI progressively showing assistant output during generation, but without its full provider, session, markdown, or persistence layers.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added `POST /api/chat/stream`.
- Kept old non-streaming `POST /api/chat` as fallback.
- Sent `stream: true` to the OpenAI-compatible chat completions endpoint.
- Parsed provider SSE-style `data:` events.
- Extracted `choices[0].delta.content` from each provider event.
- Forwarded text chunks to the frontend as a plain text stream.
- Added a minimal frontend streaming mode checkbox.
- Used browser `fetch` and `ReadableStream` to read chunks.
- Displayed the assistant reply as chunks arrive.

### Exact Commands To Run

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

Expected UI behavior:

- The page shows `Stage 6 streaming chat is running`.
- `Streaming mode` is checked by default.
- Typing a message and clicking Send shows your user message immediately.
- The Send button changes to `Sending...`.
- The page shows `Streaming assistant...`.
- The assistant message fills in progressively as chunks arrive.
- Unchecking `Streaming mode` uses the old non-streaming `/api/chat` fallback.

Actual verification:

```text
npm.cmd run build
ProviderUrl=https://example.test/v1/chat/completions
StreamFlag=True
Chunks=['Hel', 'lo']
Joined=Hello
Closed=True
```

### Manual Verification Checklist

- [x] Backend has `POST /api/chat/stream`.
- [x] Backend keeps non-streaming `POST /api/chat`.
- [x] Backend sends `stream: true` to the provider.
- [x] Backend parses provider `data:` events.
- [x] Backend forwards text chunks to the frontend.
- [x] Mocked provider chunks join into `Hello`.
- [x] Provider stream is closed after parsing.
- [x] Frontend build passes.
- [x] Frontend has a streaming mode send flow.
- [x] Frontend displays assistant text as chunks arrive.
- [x] UI remains minimal.
- [x] No database was added.
- [x] No authentication was added.
- [x] No markdown rendering was added.
- [x] No multiple-provider support was added.
- [ ] Run both servers with real environment variables.
- [ ] Send a message with `Streaming mode` checked.
- [ ] Confirm the assistant reply appears progressively.
- [ ] Uncheck `Streaming mode` and confirm the non-streaming fallback still works.

### Git Commit Message Suggestion

```text
Add streaming chat responses
```

### Comprehension Questions

1. Why does the backend send `stream: true` to the model provider?
2. What part of each provider streaming event becomes visible text in the frontend?
3. Why does this project use `fetch` with `ReadableStream` instead of browser `EventSource`?

## Stage 7 - SQLite Persistence

### Concept Explanation

- Why chat apps need persistence: messages kept only in frontend memory disappear after refresh, while database-backed messages can be loaded again.
- SQLite: a lightweight database stored in a local file, with no separate database server to run.
- Table: a structured collection of rows for one kind of data, such as conversations or messages.
- Separate conversations and messages tables: one conversation can have many messages, so separating them keeps the one-to-many relationship clear.
- `role=user/assistant`: `user` messages come from the person using the app, and `assistant` messages come from the model response.

### Files To Modify

- `backend/app/main.py`
- `backend/.gitignore`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added SQLite database initialization.
- Added `conversations` table with `id`, `title`, and `created_at`.
- Added `messages` table with `id`, `conversation_id`, `role`, `content`, and `created_at`.
- Added `POST /api/conversations`.
- Added `GET /api/conversations`.
- Added `GET /api/conversations/{id}/messages`.
- Added `POST /api/conversations/{id}/messages`.
- Saved user and assistant messages when chat requests include `conversation_id`.
- Added a frontend conversation list.
- Added new conversation creation.
- Loaded messages when selecting a conversation.
- Sent `conversation_id` during chat so messages are persisted.

### Exact Commands To Run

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

Expected UI behavior:

- The page shows `Stage 7 SQLite persistence is running`.
- The left side shows the conversation list.
- Clicking `New` creates a conversation.
- Selecting a conversation loads its saved messages.
- Sending a chat message saves both the user message and assistant reply.
- Refreshing the page keeps the conversation and messages available.

Actual verification:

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

### Manual Verification Checklist

- [x] SQLite is used.
- [x] `conversations` table exists.
- [x] `messages` table exists.
- [x] `POST /api/conversations` exists.
- [x] `GET /api/conversations` exists.
- [x] `GET /api/conversations/{id}/messages` exists.
- [x] `POST /api/conversations/{id}/messages` exists.
- [x] User messages are saved during chat.
- [x] Assistant messages are saved during chat.
- [x] Frontend build passes.
- [x] `POST /api/conversations` can create a default `New conversation`.
- [x] Temporary SQLite verification can create and read both tables.
- [x] Non-streaming chat saves user and assistant messages.
- [x] Streaming helper saves assistant output after chunks finish.
- [x] Frontend shows a conversation list.
- [x] Frontend can create a new conversation.
- [x] Frontend loads messages when selecting a conversation.
- [x] No auth was added.
- [x] No RAG was added.
- [x] No multi-user support was added.
- [x] No migration framework was added.
- [ ] Run both servers.
- [ ] Create a new conversation.
- [ ] Send a message and receive an assistant reply.
- [ ] Refresh the browser.
- [ ] Confirm the conversation still appears in the list.
- [ ] Select the conversation and confirm the messages are still there.

### Git Commit Message Suggestion

```text
Add SQLite conversation persistence
```

### Comprehension Questions

1. Why do messages need a `conversation_id` column?
2. Why is SQLite a good fit for this learning stage?
3. What is the difference between a `conversation` row and a `message` row?

## Stage 8 - Minimal User Authentication

### Concept Explanation

- Password hashing: store a salted PBKDF2 hash instead of the original password.
- Plaintext password danger: anyone who can read the database could immediately use leaked passwords.
- Session vs JWT: a session cookie stores an opaque token and the backend looks it up, while a JWT carries signed claims inside the token.
- Current user: `GET /api/me` returns the user attached to the browser's current session cookie.
- Authentication vs authorization: authentication identifies the user, while authorization checks whether that user can access a resource.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added a `users` table.
- Added a `sessions` table for opaque session tokens.
- Hashed passwords with Python standard-library PBKDF2.
- Added `POST /api/auth/register`.
- Added `POST /api/auth/login`.
- Added `POST /api/auth/logout`.
- Added `GET /api/me`.
- Set an HttpOnly session cookie after register/login.
- Updated CORS to allow credentials from the frontend.
- Added `user_id` ownership to conversations.
- Filtered conversation lists by the current user.
- Blocked message access when the conversation belongs to another user.
- Added a minimal login/register UI.
- Showed the current username after login.
- Hid chat until the user is logged in.

### Exact Commands To Run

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

Optional API-only two-user check:

```powershell
$alice = New-Object Microsoft.PowerShell.Commands.WebRequestSession
$bob = New-Object Microsoft.PowerShell.Commands.WebRequestSession

Invoke-RestMethod -WebSession $alice -Method Post -Uri http://localhost:8081/api/auth/register -ContentType application/json -Body '{"username":"alice","password":"secret-a"}'
$aliceConversation = Invoke-RestMethod -WebSession $alice -Method Post -Uri http://localhost:8081/api/conversations -ContentType application/json -Body '{"title":"Alice chat"}'

Invoke-RestMethod -WebSession $bob -Method Post -Uri http://localhost:8081/api/auth/register -ContentType application/json -Body '{"username":"bob","password":"secret-b"}'
Invoke-RestMethod -WebSession $bob -Uri http://localhost:8081/api/conversations
Invoke-RestMethod -WebSession $bob -Uri "http://localhost:8081/api/conversations/$($aliceConversation.id)/messages"
```

The final command should fail with `404` because Bob cannot access Alice's conversation.

### Expected Output

Expected UI behavior:

- Logged-out visitors see login/register controls.
- Chat is hidden until login succeeds.
- Registering or logging in shows `Signed in as <username>`.
- Clicking `New` creates a conversation owned by the logged-in user.
- Logging out returns to the auth screen.
- A second user does not see the first user's conversations.

Actual verification:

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

### Manual Verification Checklist

- [x] `users` table is created.
- [x] `sessions` table is created.
- [x] Passwords are stored as PBKDF2 hashes.
- [x] `POST /api/auth/register` works.
- [x] `POST /api/auth/login` works.
- [x] `GET /api/me` returns the current user when logged in.
- [x] `POST /api/auth/logout` clears the session.
- [x] Anonymous users cannot list conversations.
- [x] Conversations include `user_id` ownership.
- [x] Users can only list their own conversations.
- [x] Users cannot read another user's conversation messages.
- [x] Frontend build passes.
- [x] Frontend sends credentials with API calls.
- [x] Frontend shows login/register while logged out.
- [x] Frontend shows current user while logged in.
- [x] Frontend hides chat until logged in.
- [x] No OAuth was added.
- [x] No admin roles were added.
- [x] No email verification was added.
- [x] No password reset was added.
- [x] Open WebUI's full auth system was not implemented.
- [ ] Run both servers.
- [ ] Register user Alice.
- [ ] Create a conversation as Alice.
- [ ] Log out.
- [ ] Register or log in as Bob.
- [ ] Confirm Bob does not see Alice's conversation.
- [ ] Log out and log back in as Alice.
- [ ] Confirm Alice's conversation is still visible.

### Git Commit Message Suggestion

```text
Add minimal user authentication
```

### Comprehension Questions

1. Why does the backend store a password hash instead of the password text?
2. What does `/api/me` tell the frontend?
3. Why does `GET /api/conversations` need to filter by `user_id`?

## Stage 9 - Model Settings Page

### Concept Explanation

- Provider: the service that runs the model behind an OpenAI-compatible API.
- Model config: the base URL, API key, and model name the backend needs before it can call the provider.
- API key handling: API keys are secrets, so this stage stores the key in SQLite only for local learning and does not send the saved key back to the browser.
- Env vars vs DB settings: env vars must be set in PowerShell before starting the backend, while DB settings are saved through the app and reused after restart.
- Open WebUI comparison: official Open WebUI has richer provider management, permissions, model discovery, and deployment-grade secret handling; this mini version has one simple OpenAI-compatible config.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added a `model_settings` table.
- Stored settings per logged-in user.
- Stored API key in a clearly named `api_key_local_learning_only` column.
- Added `GET /api/settings/model`.
- Added `POST /api/settings/model`.
- Added `POST /api/settings/model/test`.
- Stopped requiring `OPENAI_API_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` for chat.
- Updated chat and streaming chat to use saved model settings.
- Added a Settings view to the frontend.
- Added fields for API Base URL, API Key, and Model Name.
- Added Save and Test connection buttons.
- Kept the saved API key hidden from the browser after saving.

### Exact Commands To Run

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

Expected UI behavior:

- Log in or register.
- Click `Settings`.
- Enter API Base URL, API Key, and Model Name.
- Click `Save`.
- Click `Test connection`.
- A success message appears if the provider responds.
- Return to `Chat` and send a message.
- Chat uses the saved settings instead of PowerShell environment variables.

Actual verification:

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

### Manual Verification Checklist

- [x] Model settings storage exists.
- [x] Settings are stored per logged-in user.
- [x] API Base URL is saved.
- [x] API key is saved in a clearly local-learning-only column.
- [x] Saved API key is not returned to the frontend.
- [x] Model name is saved.
- [x] `GET /api/settings/model` works.
- [x] `POST /api/settings/model` works.
- [x] `POST /api/settings/model/test` works with a mocked provider.
- [x] Chat uses saved settings.
- [x] Streaming chat uses saved settings.
- [x] Frontend build passes.
- [x] Frontend has a Settings view.
- [x] Frontend has API Base URL, API Key, and Model Name fields.
- [x] Frontend has Save and Test connection buttons.
- [x] No full provider management was added.
- [x] No complex secrets management was added.
- [ ] Run both servers.
- [ ] Register or log in.
- [ ] Open Settings.
- [ ] Save a real provider configuration.
- [ ] Click Test connection and confirm success.
- [ ] Open Chat and send a message.
- [ ] Confirm chat uses the saved configuration.

### Git Commit Message Suggestion

```text
Add minimal model settings page
```

### Comprehension Questions

1. Why does chat need an API Base URL, API key, and model name?
2. Why does the backend avoid sending the saved API key back to the frontend?
3. What is the main convenience difference between PowerShell environment variables and saved DB settings?

## Stage 10 - Simplest RAG

### Concept Explanation

- RAG: Retrieval-Augmented Generation, where the app retrieves relevant document text before asking the model to answer.
- Retrieve / augment / generate: retrieve finds matching chunks, augment inserts those chunks into the prompt, and generate asks the model to answer with that context.
- Chunking: splitting a longer document into smaller searchable pieces.
- Keyword search vs semantic search: keyword search matches literal words, while semantic search understands meaning through embeddings; this stage uses only keyword search.
- Learning value: this keeps the RAG flow visible without adding embeddings, vector databases, PDF parsing, or web search.

### Files To Modify

- `backend/app/main.py`
- `frontend/src/routes/+page.svelte`
- `PROGRESS.md`
- `PARITY_CHECK.md`
- `LEARNING_LOG.md`

### Minimal Implementation

- Added a `documents` table.
- Added a `document_chunks` table.
- Added `POST /api/documents` for `.txt` uploads.
- Added `GET /api/documents` to list uploaded documents.
- Added `POST /api/rag/search` for keyword search.
- Split uploaded text into word-based chunks.
- Retrieved top matching chunks during chat.
- Injected retrieved chunks into the model prompt.
- Returned retrieved chunks from non-streaming chat.
- Added chunk IDs to streaming chat response headers.
- Added a frontend `Docs` view.
- Added `.txt` file selection and upload.
- Displayed uploaded documents.
- Displayed chunks used for the latest chat response.

### Exact Commands To Run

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

Expected UI behavior:

- Log in or register.
- Save model settings if they are not already saved.
- Click `Docs`.
- Upload `luma-notes.txt`.
- Confirm the document appears in the uploaded document list.
- Click `Chat`.
- Ask: `What database does Luma use?`
- The assistant should answer using the document context.
- The page should show the chunk from `luma-notes.txt` that was used.

Actual verification:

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

### Manual Verification Checklist

- [x] `.txt` uploads are accepted.
- [x] Non-`.txt` uploads are rejected.
- [x] Documents are stored in SQLite.
- [x] Chunks are stored in SQLite.
- [x] Uploaded documents can be listed.
- [x] Keyword search returns matching chunks.
- [x] Chat retrieves matching chunks.
- [x] Chat injects retrieved context into the model prompt.
- [x] Non-streaming chat returns used chunks.
- [x] Frontend build passes.
- [x] Frontend has a `Docs` view.
- [x] Frontend uploads `.txt` content.
- [x] Frontend lists uploaded documents.
- [x] Frontend displays chunks used for the latest response.
- [x] No embeddings were added.
- [x] No vector database was added.
- [x] No PDF support was added.
- [x] No web search was added.
- [ ] Run both servers.
- [ ] Log in or register.
- [ ] Save model settings.
- [ ] Upload `luma-notes.txt`.
- [ ] Ask `What database does Luma use?`
- [ ] Confirm the assistant answers from the file.
- [ ] Confirm the page shows the chunk used.

### Git Commit Message Suggestion

```text
Add simple keyword RAG
```

### Comprehension Questions

1. What are the three steps in retrieve / augment / generate?
2. Why do we split a document into chunks before searching it?
3. Why can keyword search miss relevant text that semantic search might find?

## Next Stage Template

Use this template for each future stage:

```markdown
## Stage N - Name

### Concept Explanation

### Files To Modify

### Minimal Implementation

### Exact Commands To Run

### Expected Output

### Manual Verification Checklist

### Git Commit Message Suggestion

### Comprehension Questions

1.
2.
3.
```

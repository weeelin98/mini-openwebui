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

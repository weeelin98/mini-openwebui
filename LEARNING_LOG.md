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

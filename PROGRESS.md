# Progress

This file tracks the learning rebuild by stage. Each stage should be completed, verified, and committed before starting the next one.

## Current Status

Current stage: Stage 2 - Frontend Hello World

## Stages

| Stage | Name | Status | Goal |
| --- | --- | --- | --- |
| 0 | Learning Workspace Setup | Complete | Create learning rules, progress tracking, parity checklist, log, and architecture notes. |
| 1 | Smallest FastAPI Backend | Complete | Create a minimal FastAPI backend with `GET /health`. |
| 2 | Frontend Hello World | Not started | Create the smallest SvelteKit app and verify it runs locally. |
| 3 | Frontend Calls Backend | Not started | Connect SvelteKit to FastAPI with the health endpoint. |
| 4 | Basic Chat Layout | Not started | Build a minimal chat screen with static messages. |
| 5 | Chat API Shape | Not started | Define a simple request and response contract for chat. |
| 6 | Local Mock Chat | Not started | Return mock assistant responses from the backend. |
| 7 | Streaming Basics | Not started | Learn and implement a minimal streaming response. |
| 8 | Model Provider Abstraction | Not started | Add a simple provider interface without recreating official Open WebUI complexity. |
| 9 | Settings Basics | Not started | Add minimal settings for backend URL or model choice. |
| 10 | Persistence Basics | Not started | Save simple chat history locally or in a small backend store. |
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

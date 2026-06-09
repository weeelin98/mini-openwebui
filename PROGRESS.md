# Progress

This file tracks the learning rebuild by stage. Each stage should be completed, verified, and committed before starting the next one.

## Current Status

Current stage: Stage 4 - Basic Chat Layout

## Stages

| Stage | Name | Status | Goal |
| --- | --- | --- | --- |
| 0 | Learning Workspace Setup | Complete | Create learning rules, progress tracking, parity checklist, log, and architecture notes. |
| 1 | Smallest FastAPI Backend | Complete | Create a minimal FastAPI backend with `GET /health`. |
| 2 | Frontend Hello World | Complete | Create the smallest SvelteKit app and verify it runs locally. |
| 3 | Frontend Calls Backend | Complete | Connect SvelteKit to FastAPI with the health endpoint. |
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

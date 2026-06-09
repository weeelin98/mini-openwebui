# Parity Check

This file compares the mini learning version with official Open WebUI. The goal is educational parity, not full feature parity.

## Reference Paths

- Official Open WebUI source: `C:\OpenWebui\open-webui`
- Mini learning project: `C:\OpenWebui\minopenwebui`

## Comparison Table

| Area | Official Open WebUI | Mini Version Target | Mini Status | Notes |
| --- | --- | --- | --- | --- |
| Project structure | Full production monorepo with frontend, backend, integrations, and tooling. | Small two-part project: SvelteKit frontend and FastAPI backend. | Started | `backend/app/main.py` and `backend/requirements.txt` now exist. |
| Frontend framework | Svelte/SvelteKit-based UI. | SvelteKit learning frontend. | Not started | Match the broad framework, not every component. |
| Backend framework | Python backend with many routes, services, and integrations. | FastAPI learning backend. | Started | Stage 1 implements only `GET /health`. |
| Chat UI | Rich chat interface with history, models, files, settings, and advanced interactions. | Minimal chat interface with messages, input, and send action. | Not started | Add complexity only after basics are clear. |
| Chat API | Production API supporting model providers, streaming, auth, and persistence. | Simple chat endpoint returning mock or provider-backed responses. | Not started | Define a small contract first. |
| Streaming | Supports streaming model responses. | Minimal streaming demo after basic chat works. | Not started | Learn server-sent events or fetch streaming carefully. |
| Authentication | Full user/session/auth support. | Initially omitted. | Intentionally omitted | Add only as a later learning stage if needed. |
| Persistence | Stores users, chats, settings, files, and more. | Initially no database, then simple chat persistence later. | Not started | Avoid persistence until request flow is understood. |
| Model providers | Multiple provider integrations and configuration paths. | One simple provider path or mock provider first. | Not started | Provider abstraction comes after mock chat. |
| File upload/RAG | Advanced upload, retrieval, and document features. | Omitted for early stages. | Intentionally omitted | Can become a later optional track. |
| Admin/settings | Extensive configuration and admin controls. | Minimal settings only. | Not started | Keep settings tied to features already built. |
| Theming | Polished production UI and theme system. | Clean but simple learning UI. | Not started | Avoid spending early stages on visual complexity. |
| Testing | Production test and quality tooling. | Small targeted checks per stage. | Not started | Tests should match the stage's risk level. |

## Stage 1 Parity Note

Decision: `Implement`

The official Open WebUI backend is much larger and supports many routes, providers, settings, persistence, and authentication. The mini version currently implements only a health endpoint:

```text
GET /health -> {"status": "ok"}
```

Intentionally omitted in this stage:

- Chat
- Frontend
- Database
- Authentication
- Model providers
- Streaming

## Parity Review Method

For each feature considered:

1. Inspect the official project at `C:\OpenWebui\open-webui`.
2. Identify the user-facing behavior.
3. Identify the smallest teachable version.
4. Decide whether to implement, defer, or omit.
5. Record the decision in this file.

## Parity Decision Labels

- `Implement`: Build a simplified version.
- `Defer`: Useful, but too advanced for the current stage.
- `Omit`: Not needed for the learning goal.
- `Reference only`: Study the official behavior without rebuilding it.

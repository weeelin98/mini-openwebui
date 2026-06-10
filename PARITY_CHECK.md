# Parity Check

This file compares the mini learning version with official Open WebUI. The goal is educational parity, not full feature parity.

## Reference Paths

- Official Open WebUI source: `C:\OpenWebui\open-webui`
- Mini learning project: `C:\OpenWebui\minopenwebui`

## Comparison Table

| Area | Official Open WebUI | Mini Version Target | Mini Status | Notes |
| --- | --- | --- | --- | --- |
| Project structure | Full production monorepo with frontend, backend, integrations, and tooling. | Small two-part project: SvelteKit frontend and FastAPI backend. | Started | Backend and frontend directories now exist. |
| Frontend framework | Svelte/SvelteKit-based UI. | SvelteKit learning frontend. | Started | Stage 2 implements only one SvelteKit home page. |
| Backend framework | Python backend with many routes, services, and integrations. | FastAPI learning backend. | Started | Stage 1 implements only `GET /health`. |
| Frontend/backend connection | Official frontend calls many backend APIs. | Frontend calls one health endpoint. | Started | Stage 3 connects the home page to `GET /health`. |
| Chat UI | Rich chat interface with history, models, files, settings, and advanced interactions. | Minimal chat interface with messages, input, and send action. | Started | Stage 4 adds in-memory fake chat. |
| Chat API | Production API supporting model providers, streaming, auth, and persistence. | Simple chat endpoint returning one provider-backed response. | Started | Stage 5 calls an OpenAI-compatible chat completions endpoint. |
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

## Stage 2 Parity Note

Decision: `Implement`

The official Open WebUI frontend is a full Svelte/SvelteKit application with routing, chat views, settings, authentication-aware UI, and many components. The mini version currently implements only one SvelteKit home page:

```text
Mini Open WebUI
Stage 2 frontend is running
```

Intentionally omitted in this stage:

- Backend calls
- Chat
- Tailwind
- Authentication
- Database
- Model/provider UI

## Stage 3 Parity Note

Decision: `Implement`

The official Open WebUI frontend communicates with many backend routes for chat, models, auth-aware state, settings, and more. The mini version currently makes only one browser request:

```text
GET http://localhost:8081/health
```

The backend still returns:

```json
{"status":"ok"}
```

Intentionally omitted in this stage:

- Chat
- Database
- Authentication
- Model/provider calls
- Streaming
- Frontend routing beyond the home page

## Stage 4 Parity Note

Decision: `Implement`

The official Open WebUI chat flow talks to real model providers, supports richer message state, can stream responses, and integrates with persistence and user/session behavior. The mini version currently implements only fake echo chat:

```text
POST /api/chat
Request:  {"message":"hello"}
Response: {"reply":"Echo: hello"}
```

Intentionally omitted in this stage:

- Real model integration
- Database persistence
- Authentication
- Streaming
- Chat sessions
- Model selection

## Stage 5 Parity Note

Decision: `Implement`

The official Open WebUI supports configurable providers, model lists, auth-aware settings, persistence, streaming, and richer chat state. The mini version now keeps a single backend endpoint and sends one non-streaming chat completion request:

```text
POST /api/chat
-> POST {OPENAI_API_BASE_URL}/chat/completions
-> {"reply":"..."}
```

Configuration is limited to:

```text
OPENAI_API_BASE_URL
OPENAI_API_KEY
OPENAI_MODEL
```

Intentionally omitted in this stage:

- Streaming
- Database persistence
- Authentication
- Multiple provider configuration
- Model listing
- Conversation persistence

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

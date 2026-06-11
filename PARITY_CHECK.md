# Parity Check

This file compares the mini learning version with official Open WebUI. The goal is educational parity, not full feature parity.

## Reference Paths

- Official Open WebUI source: `C:\OpenWebui\open-webui`
- Mini learning project: `C:\OpenWebui\minopenwebui`
- Note: the comparison prompt mentioned `C:\OpenWebui\mini-open-webui`, but the active mini workspace for this learning project is `C:\OpenWebui\minopenwebui`.

## Official Source Review - 2026-06-11

Scope: the prompt did not name one specific feature, so this review covers the learning modules built so far: health/app startup, frontend routing, chat request, streaming, conversation persistence, auth, model provider/settings, and RAG.

### Flow Comparison

| Area | My mini flow | Official Open WebUI likely flow | Important official files to read |
| --- | --- | --- | --- |
| Health and app startup | FastAPI creates `app`, initializes SQLite tables on import/startup, exposes `GET /health -> {"status":"ok"}`. | FastAPI uses an async lifespan, initializes config, Redis/task workers, model cache, tool servers, routers, static assets, readiness checks, and database health checks. | `backend/open_webui/main.py`, `backend/open_webui/config.py`, `backend/open_webui/internal/db.py`, `backend/open_webui/socket/main.py` |
| Frontend routing | One SvelteKit page at `/` contains auth, chat, documents, and settings views as local state. | SvelteKit route tree separates root layout, app layout, auth page, chat home, chat-by-id page, admin settings, workspace knowledge, and many components. | `src/routes/+layout.svelte`, `src/routes/+layout.js`, `src/routes/(app)/+layout.svelte`, `src/routes/(app)/+page.svelte`, `src/routes/(app)/c/[id]/+page.svelte`, `src/routes/auth/+page.svelte` |
| Chat request | Frontend calls `POST /api/chat` with one message and optional conversation id. Backend reads saved settings, retrieves keyword RAG chunks, calls one OpenAI-compatible `/chat/completions`, saves user and assistant messages, returns `{"reply":"..."}`. | Frontend `Chat.svelte` builds rich chat payloads with model, history, files, tools, params, metadata, and stream preference. Backend processes payload through middleware, resolves model/provider, applies model access, filters/system prompts/tools/RAG, then calls OpenAI/Ollama/function routes. | `src/lib/components/chat/Chat.svelte`, `src/lib/apis/index.ts`, `backend/open_webui/main.py`, `backend/open_webui/utils/middleware.py`, `backend/open_webui/utils/chat.py`, `backend/open_webui/routers/openai.py`, `backend/open_webui/routers/ollama.py` |
| Streaming response | Frontend uses `fetch()` and `ReadableStream.getReader()` to append plain text chunks. Backend requests provider streaming and forwards text chunks. | Official code generally treats provider streaming as SSE, parses OpenAI-style delta events, forwards sources/usage/model selection/errors, supports cancellation/background cleanup, and throttles UI rendering. | `src/lib/apis/streaming/index.ts`, `src/lib/components/chat/Chat.svelte`, `src/lib/components/chat/Messages.svelte`, `backend/open_webui/utils/chat.py`, `backend/open_webui/utils/middleware.py`, `backend/open_webui/routers/openai.py` |
| Conversation persistence | SQLite tables `conversations` and `messages`, scoped by `user_id`, store title, role, content, and timestamps. | Official chat persistence stores richer chat JSON, message maps, per-message records, folders, tags, pinned/archive/share state, stats/export, file links, access checks, and search. | `backend/open_webui/routers/chats.py`, `backend/open_webui/models/chats.py`, `backend/open_webui/models/chat_messages.py`, `backend/open_webui/models/messages.py` |
| Auth | Local username/password, PBKDF2 password hash, opaque session id in an HttpOnly cookie, `GET /api/me`, user-owned conversations/documents/settings. | Official auth supports bcrypt/JWT/cookies/API keys plus optional OAuth/OIDC/LDAP/trusted-header behavior, roles, signup policy, session invalidation, user metadata, groups, and admin paths. | `backend/open_webui/routers/auths.py`, `backend/open_webui/utils/auth.py`, `backend/open_webui/models/auths.py`, `backend/open_webui/models/users.py`, `src/lib/apis/auths/index.ts`, `src/routes/auth/+page.svelte` |
| Model provider and settings | One saved OpenAI-compatible provider per user: API base URL, local-learning API key, model name, and a test connection endpoint. Chat always uses this one config. | Official Open WebUI supports multiple OpenAI-compatible and Ollama connections, model discovery/cache, per-provider config, admin updates, model access control, Azure/Responses API adaptations, pipelines, direct connections, and custom headers/cookies. | `backend/open_webui/routers/configs.py`, `backend/open_webui/routers/openai.py`, `backend/open_webui/routers/ollama.py`, `backend/open_webui/models/models.py`, `backend/open_webui/config.py`, `src/lib/components/chat/Settings/*`, `src/routes/(app)/admin/settings/[tab]/+page.svelte` |
| RAG and files | Upload `.txt` content, split into fixed-size word chunks, store chunks in SQLite, keyword-rank chunks, inject top matches into prompt, return used chunks. | Official file/RAG flow stores uploaded files, processes many file types, tracks processing state, extracts text, embeds chunks, writes to vector DB collections, links files to knowledge bases, applies access control, and returns sources/citations. | `backend/open_webui/routers/files.py`, `backend/open_webui/routers/retrieval.py`, `backend/open_webui/routers/knowledge.py`, `backend/open_webui/models/files.py`, `backend/open_webui/models/knowledge.py`, `backend/open_webui/utils/files.py`, `backend/open_webui/utils/embeddings.py`, `backend/open_webui/retrieval/*`, `src/lib/apis/files/index.ts`, `src/lib/apis/retrieval/index.ts`, `src/lib/apis/knowledge/index.ts`, `src/lib/components/workspace/Knowledge*` |

### Similarities

- Both projects use a Svelte/SvelteKit frontend and a Python web backend.
- Both expose a backend health endpoint.
- Both route chat through browser fetch calls to backend APIs.
- Both distinguish user messages from assistant messages.
- Both support streaming as an incremental response flow.
- Both store chats and user-scoped data.
- Both can send requests to OpenAI-compatible chat completions APIs.
- Both use document context to augment chat prompts.

### Differences

- The mini backend is currently one educational FastAPI file; official Open WebUI splits routing, models, middleware, provider logic, config, auth, and utilities across many modules.
- The mini frontend is one Svelte page; official Open WebUI has a route tree, shared stores, API helper modules, and many chat/workspace/settings components.
- The mini chat endpoint owns persistence and provider calls directly; official Open WebUI separates chat generation from chat history management.
- The mini stream forwards plain text chunks; official Open WebUI handles OpenAI-style SSE deltas, source events, usage events, error events, and UI throttling.
- The mini database schema is hand-created SQLite tables; official Open WebUI has a broader database model with migrations, async sessions, access control, metadata, exports, and search.
- The mini RAG path is keyword-only; official Open WebUI has file processing, embeddings, vector retrieval, knowledge bases, citations, and permissions.

### Intentional Simplifications

- Keep one provider config before learning provider registries.
- Keep one-page frontend state before learning global stores and nested route layouts.
- Use SQLite directly before learning ORM/session/migration layers.
- Use an opaque local session cookie before learning JWT invalidation, OAuth, roles, and API keys.
- Use keyword search before learning embeddings and vector databases.
- Return simple JSON/plain text before learning official-style event streams and metadata events.

### What To Learn Next

1. Split the mini backend into routers and small service modules once the single-file version becomes hard to navigate.
2. Split the mini frontend into routes and reusable components: auth, chat, documents, settings, conversation list, and message list.
3. Study official streaming more deeply: SSE parsing, `[DONE]`, error events, citations/sources, and cancellation.
4. Add lightweight migrations before changing the database schema again.
5. Learn embeddings and vector retrieval after the current keyword RAG is comfortable.
6. Study official model/provider config after the single-provider settings page feels solid.

## Comparison Table

| Area | Official Open WebUI | Mini Version Target | Mini Status | Notes |
| --- | --- | --- | --- | --- |
| Project structure | Full production monorepo with frontend, backend, integrations, and tooling. | Small two-part project: SvelteKit frontend and FastAPI backend. | Started | Backend and frontend directories now exist. |
| Frontend framework | Svelte/SvelteKit-based UI. | SvelteKit learning frontend. | Started | Stage 2 implements only one SvelteKit home page. |
| Backend framework | Python backend with many routes, services, and integrations. | FastAPI learning backend. | Started | Stage 1 implements only `GET /health`. |
| Frontend/backend connection | Official frontend calls many backend APIs. | Frontend calls one health endpoint. | Started | Stage 3 connects the home page to `GET /health`. |
| Chat UI | Rich chat interface with history, models, files, settings, and advanced interactions. | Minimal chat interface with conversations, messages, input, and send action. | Started | Stage 7 adds a conversation list and persisted messages. |
| Chat API | Production API supporting model providers, streaming, auth, and persistence. | Simple chat endpoint returning one provider-backed response. | Started | Stage 5 calls an OpenAI-compatible chat completions endpoint. |
| Streaming | Supports streaming model responses. | Minimal streaming response path. | Started | Stage 6 adds `POST /api/chat/stream` and frontend chunk rendering. |
| Authentication | Full user/session/auth support. | Minimal local username/password auth with an HttpOnly session cookie. | Started | Stage 8 adds register, login, logout, `/api/me`, and per-user conversation access. |
| Persistence | Stores users, chats, settings, files, and more. | SQLite users, sessions, conversations, messages, model settings, documents, and chunks only. | Started | Stage 10 adds local document and chunk storage. |
| Model providers | Multiple provider integrations and configuration paths. | One saved OpenAI-compatible provider config per user. | Started | Stage 9 saves API base URL, API key, and model name. |
| File upload/RAG | Advanced upload, retrieval, embeddings, vector search, document parsing, and RAG features. | `.txt` upload, chunking, keyword search, and prompt injection only. | Started | Stage 10 adds the simplest RAG flow without embeddings or vector DBs. |
| Admin/settings | Extensive configuration and admin controls. | Minimal local model settings page. | Started | Stage 9 adds only model connection settings. |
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

## Stage 6 Parity Note

Decision: `Implement`

The official Open WebUI can stream responses through its richer chat stack, provider settings, message state, markdown rendering, cancellation behavior, and persistence. The mini version now implements only the smallest streaming path:

```text
POST /api/chat/stream
-> POST {OPENAI_API_BASE_URL}/chat/completions with "stream": true
-> plain text chunks to the frontend
```

The old fallback remains:

```text
POST /api/chat
-> {"reply":"..."}
```

Intentionally omitted in this stage:

- Database persistence
- Authentication
- Markdown rendering
- Multiple providers
- Stream cancellation
- Token usage display

## Stage 7 Parity Note

Decision: `Implement`

The official Open WebUI persists much more than conversations and messages, including users, settings, files, provider configuration, and richer chat metadata. The mini version now persists only the smallest useful chat history model:

```text
conversations
- id
- title
- created_at

messages
- id
- conversation_id
- role
- content
- created_at
```

The local database file is:

```text
C:\OpenWebui\minopenwebui\backend\miniopenwebui.sqlite3
```

Intentionally omitted in this stage:

- Authentication
- Multi-user ownership
- RAG
- File storage
- Full migration framework
- Message metadata beyond role/content/time

## Stage 8 Parity Note

Decision: `Implement`

The official Open WebUI auth system is production-oriented and supports a broader user/session model, configuration options, permissions, and deployment scenarios. The mini version now implements only the smallest local learning version:

```text
POST /api/auth/register
POST /api/auth/login
POST /api/auth/logout
GET /api/me
```

Authentication uses:

```text
users
- id
- username
- password_hash
- created_at

sessions
- id
- user_id
- created_at
```

Conversations now belong to a user:

```text
conversations.user_id -> users.id
```

Intentionally omitted in this stage:

- OAuth
- Admin roles
- Email verification
- Password reset
- JWT rotation
- Session expiration
- Open WebUI's full auth settings and policy system

## Stage 9 Parity Note

Decision: `Implement`

The official Open WebUI has a much richer provider and settings system, including multiple providers, admin configuration, model discovery, permissions, and deployment-aware secret handling. The mini version now implements only one local OpenAI-compatible settings path:

```text
GET /api/settings/model
POST /api/settings/model
POST /api/settings/model/test
```

The saved settings are:

```text
model_settings
- user_id
- api_base_url
- api_key_local_learning_only
- model_name
- updated_at
```

Chat now uses the saved settings instead of PowerShell environment variables:

```text
POST /api/chat
POST /api/chat/stream
-> saved API Base URL + saved API Key + saved Model Name
```

Intentionally omitted in this stage:

- Multiple provider profiles
- Provider-specific forms
- Model list syncing
- Admin-level shared settings
- Production-grade secret storage
- Key encryption
- Usage limits or billing display

## Stage 10 Parity Note

Decision: `Implement`

The official Open WebUI has more advanced document and RAG capabilities, including richer file handling, embedding pipelines, vector retrieval, metadata, permissions, and provider-specific behavior. The mini version now implements only the core learning flow:

```text
Upload .txt -> split into chunks -> keyword search -> inject matching chunks into chat prompt
```

Storage is limited to:

```text
documents
- id
- user_id
- filename
- created_at

document_chunks
- id
- document_id
- chunk_index
- content
- created_at
```

The new learning endpoints are:

```text
POST /api/documents
GET /api/documents
POST /api/rag/search
```

Chat now retrieves context before model calls:

```text
POST /api/chat
POST /api/chat/stream
-> keyword search user documents
-> inject top chunks into model prompt
```

Intentionally omitted in this stage:

- Embeddings
- Vector databases
- PDF parsing
- Web search
- File deletion
- Document permissions beyond the current user
- Semantic ranking
- Citations beyond showing retrieved chunks

## Stage 12 Teaching Review Parity Note

Decision: `Reference only`

Stage 12 did not add features. It reviewed the mini project as a learning project and compared its current shape with official Open WebUI.

Current mini architecture:

```text
SvelteKit single page
-> FastAPI single module
-> SQLite
-> one OpenAI-compatible provider config
-> optional keyword RAG context
```

Official Open WebUI architecture is broader:

```text
SvelteKit route tree and component system
-> FastAPI app with many routers, middleware, models, services, and utilities
-> production database models and migrations
-> multiple providers and model access controls
-> advanced file processing, embeddings, vector retrieval, and knowledge bases
```

### Stage 12 Similarities

- Both have a Svelte/SvelteKit frontend.
- Both have a Python backend.
- Both support authenticated chat.
- Both persist conversations.
- Both support streaming responses.
- Both can use OpenAI-compatible chat completions.
- Both can add document context to chat.

### Stage 12 Differences

- Mini keeps most behavior in `backend/app/main.py` and `frontend/src/routes/+page.svelte`.
- Official separates behavior into many backend routers, model tables, utility layers, middleware flows, frontend routes, shared stores, and components.
- Mini uses direct SQLite and simple helper functions.
- Official uses richer models, migrations, access control, background work, config layers, and provider abstractions.
- Mini uses keyword RAG.
- Official uses advanced retrieval concepts such as file processing, embeddings, vector databases, knowledge bases, sources, and permissions.

### Stage 12 Intentional Simplifications

- No new feature work.
- No attempt to match official folder structure yet.
- No production auth hardening.
- No production secret storage.
- No vector database or embeddings.
- No official-style streaming event protocol.
- No admin settings, roles, groups, or sharing.

### Stage 12 Next Learning Targets

1. Refactor backend modules without changing behavior.
2. Refactor frontend components without changing behavior.
3. Add a minimal migration habit before future schema edits.
4. Add focused tests around security and ownership boundaries.
5. Study official streaming and RAG internals after the current simplified flows are easy to explain.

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

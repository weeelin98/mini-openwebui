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

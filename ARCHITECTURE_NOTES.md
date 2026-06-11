# Architecture Notes

This file captures architecture decisions for the mini learning rebuild.

## Current Shape

```text
minopenwebui/
  frontend/    # SvelteKit learning frontend
  backend/     # FastAPI learning backend
```

The active mini workspace is `C:\OpenWebui\minopenwebui`.

The official source used for comparison is `C:\OpenWebui\open-webui`.

Note: one comparison prompt mentioned `C:\OpenWebui\mini-open-webui`, but that path is not the active mini project path in this thread.

## Current Mini Architecture

### Frontend

- Framework: SvelteKit
- Main file: `frontend/src/routes/+page.svelte`
- Current style: one page with local state
- Current views: login/register, chat, documents, settings
- Current backend base URL: `http://localhost:8081`
- Current dev port: `5174`

The frontend currently owns UI state for:

- current user
- selected view
- conversations
- selected conversation
- messages
- streaming mode
- uploaded documents
- latest RAG chunks used
- model settings form
- loading and error states

### Backend

- Framework: FastAPI
- Main file: `backend/app/main.py`
- Current style: one educational file
- Current server port: `8081`
- Current database: SQLite at `backend/miniopenwebui.sqlite3`
- Current provider style: one saved OpenAI-compatible provider config per user

The backend currently owns:

- app startup and route registration
- CORS for the SvelteKit dev server
- SQLite connection and table creation
- local user/session auth
- conversation and message persistence
- model settings persistence and test connection
- `.txt` document ingestion
- keyword chunk search
- non-streaming and streaming chat calls

## Current API Surface

| Route | Purpose |
| --- | --- |
| `GET /health` | Confirm the backend is running. |
| `POST /api/auth/register` | Create a local learning user. |
| `POST /api/auth/login` | Log in and set a session cookie. |
| `POST /api/auth/logout` | Remove the session cookie and delete the session. |
| `GET /api/me` | Return the current authenticated user. |
| `GET /api/settings/model` | Read saved model settings for the current user. |
| `POST /api/settings/model` | Save model settings for the current user. |
| `POST /api/settings/model/test` | Test the saved model connection. |
| `POST /api/conversations` | Create a conversation. |
| `GET /api/conversations` | List the current user's conversations. |
| `GET /api/conversations/{id}/messages` | Load messages for one owned conversation. |
| `POST /api/conversations/{id}/messages` | Save a manual message into one owned conversation. |
| `POST /api/chat` | Send one non-streaming chat request. |
| `POST /api/chat/stream` | Send one streaming chat request. |
| `POST /api/documents` | Upload `.txt` content and split it into chunks. |
| `GET /api/documents` | List uploaded documents for the current user. |
| `POST /api/rag/search` | Search document chunks by keyword. |

## Current Data Model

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

conversations
- id
- user_id
- title
- created_at

messages
- id
- conversation_id
- role
- content
- created_at

model_settings
- user_id
- api_base_url
- api_key_local_learning_only
- model_name
- updated_at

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

## Main Mini Flow

```text
User
  -> SvelteKit page
  -> FastAPI route
  -> SQLite for auth/conversations/settings/documents
  -> keyword RAG search
  -> OpenAI-compatible provider
  -> FastAPI response
  -> SvelteKit UI
  -> User
```

For non-streaming chat:

```text
send message
  -> POST /api/chat
  -> save user message
  -> search top document chunks
  -> build provider messages with optional context
  -> call /chat/completions
  -> save assistant reply
  -> return {"reply": "...", "used_chunks": [...]}
```

For streaming chat:

```text
send message
  -> POST /api/chat/stream
  -> save user message
  -> search top document chunks
  -> call /chat/completions with stream=true
  -> forward chunks to frontend
  -> save final assistant reply
```

## Official Open WebUI Architecture Lessons

The official project uses the same broad product ideas but with production-scale separation:

| Concern | Mini version | Official direction to study |
| --- | --- | --- |
| App startup | Simple FastAPI app and SQLite init. | Lifespan startup, config, Redis/tasks, model cache, readiness, static assets. |
| Frontend routing | One route and local state. | Root/app layouts, auth route, chat route, chat-by-id route, admin/settings routes, workspace routes. |
| Chat generation | One route calls one provider. | Middleware prepares payloads, model access is checked, providers are routed through OpenAI/Ollama/function layers. |
| Chat persistence | Conversations and messages only. | Rich chat records, message maps, tags, folders, sharing, exports, stats, file links. |
| Streaming | Plain text chunks. | SSE delta parsing, sources, usage, selected model events, cancellation, UI throttling. |
| Auth | Local session cookie. | JWT/cookies/API keys/OAuth/OIDC/LDAP, roles, policies, session invalidation. |
| Provider settings | One user-level OpenAI-compatible config. | Multiple connections, model discovery, admin config, per-model params, Azure/Responses API support. |
| RAG | `.txt` chunking plus keyword search. | File processing, embeddings, vector DB collections, knowledge bases, access control, citations. |

## Important Official Files To Read

| Topic | Files |
| --- | --- |
| Startup and health | `backend/open_webui/main.py`, `backend/open_webui/config.py`, `backend/open_webui/internal/db.py` |
| Frontend routes | `src/routes/+layout.svelte`, `src/routes/(app)/+page.svelte`, `src/routes/(app)/c/[id]/+page.svelte`, `src/routes/auth/+page.svelte` |
| Chat UI | `src/lib/components/chat/Chat.svelte`, `src/lib/components/chat/MessageInput.svelte`, `src/lib/components/chat/Messages.svelte` |
| Chat APIs | `backend/open_webui/main.py`, `backend/open_webui/utils/chat.py`, `backend/open_webui/utils/middleware.py`, `backend/open_webui/routers/openai.py`, `backend/open_webui/routers/ollama.py` |
| Streaming | `src/lib/apis/streaming/index.ts`, `backend/open_webui/utils/chat.py`, `backend/open_webui/routers/openai.py` |
| Conversations | `backend/open_webui/routers/chats.py`, `backend/open_webui/models/chats.py`, `backend/open_webui/models/chat_messages.py` |
| Auth | `backend/open_webui/routers/auths.py`, `backend/open_webui/utils/auth.py`, `backend/open_webui/models/auths.py`, `backend/open_webui/models/users.py` |
| Provider config | `backend/open_webui/routers/configs.py`, `backend/open_webui/routers/openai.py`, `backend/open_webui/routers/ollama.py`, `backend/open_webui/models/models.py` |
| RAG and files | `backend/open_webui/routers/files.py`, `backend/open_webui/routers/retrieval.py`, `backend/open_webui/routers/knowledge.py`, `backend/open_webui/models/files.py`, `backend/open_webui/models/knowledge.py`, `backend/open_webui/retrieval/*` |

## Stage 12 Teaching Code Review

This review treats the project as a learning project. The goal is to understand the system, not to add features.

### 1. Architecture Overview

The mini app is now a complete single-user-learning-to-multi-user prototype:

```text
Browser
  -> SvelteKit page on port 5174
  -> FastAPI backend on port 8081
  -> SQLite local database
  -> OpenAI-compatible chat completions provider
```

The frontend is intentionally compact: one Svelte route owns all UI state and renders auth, chat, document upload, settings, and conversation list views.

The backend is intentionally compact: one FastAPI module owns routes, request models, database helpers, authentication helpers, RAG helpers, and provider calls.

This is excellent for learning product flow because everything is visible in a small number of files. It is now reaching the point where the next learning win is refactoring, not adding new capability.

### 2. Backend Module Explanation

Current file: `backend/app/main.py`.

Logical backend modules inside the single file:

| Logical module | Responsibility |
| --- | --- |
| Request models | Pydantic models define expected JSON bodies for auth, chat, conversations, settings, documents, and RAG search. |
| App setup | Creates the FastAPI app and CORS rules for the local SvelteKit frontend. |
| Database layer | Opens SQLite connections, creates tables, converts rows to dictionaries, and applies one simple compatibility column check. |
| Auth helpers | Normalizes usernames, hashes passwords, verifies passwords, creates sessions, sets/clears cookies, and loads the current user. |
| Conversation helpers | Creates conversations, checks ownership, saves messages, and reads messages. |
| Model settings helpers | Saves per-user API base URL, API key, and model name; hides saved keys from frontend responses. |
| RAG helpers | Tokenizes text, chunks uploaded documents, stores chunks, scores chunks by keyword matches, and builds context-aware chat messages. |
| Chat provider helpers | Builds OpenAI-compatible chat completion requests, extracts normal replies, parses streaming deltas, and saves final streamed replies. |
| Route handlers | Expose the API surface for health, auth, settings, documents, RAG search, conversations, normal chat, and streaming chat. |

The most important backend idea is ownership. Most useful data is tied to `user_id`, and routes use `get_current_user` before reading or writing private data.

### 3. Frontend Module Explanation

Current file: `frontend/src/routes/+page.svelte`.

Logical frontend modules inside the single Svelte file:

| Logical module | Responsibility |
| --- | --- |
| API helper | `requestJson` centralizes `fetch`, JSON headers, credentials, and error parsing. |
| Session startup | `onMount` checks backend health and restores the logged-in user via `/api/me`. |
| Auth UI | Login/register form calls auth endpoints and then loads settings, documents, and conversations. |
| Conversation sidebar | Lists conversations, creates a default conversation, and loads selected messages. |
| Chat UI | Holds message input, local message array, streaming toggle, send button, and chat error/loading state. |
| Streaming reader | Uses `fetch`, `response.body.getReader()`, and `TextDecoder` to append chunks to the last assistant message. |
| Documents view | Reads a `.txt` file in the browser, posts filename/content to the backend, and shows document chunk counts. |
| Settings view | Saves API base URL, API key, model name, and tests the saved connection. |
| RAG display | Shows which chunks were used for the latest response. |

The most important frontend idea is state ownership. The page keeps enough local state to make the learning flow visible, but not enough structure for a growing app.

### 4. Data Flow For Sending A Chat Message

```text
User types message
  -> sendMessage validates non-empty text
  -> ensureConversation creates one if needed
  -> frontend appends a user message locally
  -> POST /api/chat with message and conversation_id
  -> backend authenticates via session cookie
  -> backend saves user message
  -> backend searches document chunks for context
  -> backend reads saved model settings
  -> backend calls {api_base_url}/chat/completions
  -> backend extracts choices[0].message.content
  -> backend saves assistant reply
  -> backend returns {"reply": "...", "chunks": [...]}
  -> frontend appends assistant reply
  -> frontend reloads messages and conversations from SQLite-backed routes
```

The learning value here is seeing every product boundary: browser state, API request, authentication, persistence, retrieval, provider call, response parsing, and UI update.

### 5. Data Flow For Streaming

```text
User sends message with Streaming mode checked
  -> frontend calls searchContextChunks to display likely context early
  -> frontend appends an empty assistant placeholder
  -> POST /api/chat/stream with message and conversation_id
  -> backend authenticates and saves user message
  -> backend retrieves RAG chunks
  -> backend calls provider with stream=true
  -> provider returns SSE-style data lines
  -> backend parses choices[0].delta.content
  -> backend yields plain text chunks
  -> frontend reads chunks with ReadableStream
  -> frontend appends each chunk to the assistant placeholder
  -> backend saves the joined assistant text after the stream ends
  -> frontend reloads saved messages
```

The mini version deliberately converts provider SSE into plain text chunks. That keeps the browser code easy to understand, but it hides provider metadata such as usage, errors, citations, and finish reasons.

### 6. Data Flow For RAG

Upload flow:

```text
Choose .txt file
  -> browser reads file text
  -> POST /api/documents with filename and content
  -> backend validates .txt and non-empty content
  -> backend splits text into overlapping word chunks
  -> backend stores document row
  -> backend stores document_chunk rows
  -> frontend shows filename and chunk count
```

Chat retrieval flow:

```text
User asks a question
  -> backend tokenizes the question
  -> backend loads current user's chunks
  -> backend scores chunks by literal keyword frequency
  -> backend keeps top matches
  -> backend builds a prompt with context labels
  -> provider generates an answer from the augmented prompt
  -> frontend shows used chunks
```

This is real RAG in the conceptual sense: retrieve, augment, generate. It is not semantic RAG yet because it does not use embeddings or vector search.

### 7. Security Weaknesses In This Learning Version

These are acceptable for local learning, but they should be understood clearly:

- API keys are stored in SQLite as plaintext in a column marked `api_key_local_learning_only`.
- Session cookies are HttpOnly, but `secure=False` because the app runs over local HTTP.
- Sessions do not expire.
- Logout deletes the current session, but there is no session management screen or global revocation.
- There is no CSRF protection beyond SameSite=Lax.
- There is no password strength rule, rate limiting, account lockout, or brute-force protection.
- There is no email verification or password reset flow.
- Uploaded document size is not limited.
- Uploaded document content can contain prompt injection instructions.
- Retrieved private document chunks are sent to the configured model provider.
- There is no provider allowlist, so a user can save any API base URL.
- There is no production secret encryption or key management.
- There are no roles, admin policies, group permissions, or shared access controls.
- Errors are useful for learning but may reveal more implementation detail than a production app should reveal.
- SQLite is used directly without a migration framework or operational hardening.

### 8. Differences From Official Open WebUI

| Area | Mini version | Official Open WebUI |
| --- | --- | --- |
| Code organization | One backend file and one main frontend page. | Many backend routers/models/services plus many frontend routes/components/stores. |
| Chat pipeline | Direct route handles persistence, RAG, provider call, and response parsing. | Middleware and utility layers prepare payloads, apply filters/tools/RAG, enforce model access, and route to provider-specific handlers. |
| Streaming | Plain text chunks. | OpenAI-style SSE parsing with sources, selected model events, usage, errors, cancellation, and UI throttling. |
| Auth | Username/password plus opaque session cookie. | JWT/cookies/API keys/OAuth/OIDC/LDAP/trusted-header options, roles, settings, and policy controls. |
| Persistence | Minimal SQLite tables. | Rich database models, migrations, metadata, tags, folders, sharing, stats, files, knowledge, and access grants. |
| Providers | One saved OpenAI-compatible provider per user. | Multiple OpenAI/Ollama/provider connections, model discovery, model permissions, direct connections, Azure and Responses API support. |
| RAG | `.txt` upload, word chunks, keyword search. | Multi-file ingestion, extraction, embeddings, vector databases, knowledge bases, processing status, citations, and permissions. |
| UI | One learning page. | Production chat workspace with sidebars, settings, markdown, files, model selector, tools, voice/media, and admin screens. |

### 9. Suggested Next Refactors

These are refactors, not new features:

1. Split `backend/app/main.py` into `db.py`, `auth.py`, `settings.py`, `documents.py`, `conversations.py`, and `chat.py`.
2. Move FastAPI routes into routers such as `routers/auth.py`, `routers/chat.py`, and `routers/documents.py`.
3. Add response models for the main API responses so request and response shapes are both explicit.
4. Create a small provider client module for normal and streaming chat completions.
5. Create a tiny migration pattern before changing the SQLite schema again.
6. Move repeated ownership checks into clear helper functions.
7. Split `frontend/src/routes/+page.svelte` into components: `AuthPanel`, `Sidebar`, `ChatPanel`, `DocumentsPanel`, `SettingsPanel`, and `MessageList`.
8. Move frontend API calls into `frontend/src/lib/api.js`.
9. Keep UI state local at first, then introduce Svelte stores only where state is genuinely shared.
10. Add focused tests for password hashing, conversation ownership, RAG chunk search, normal chat request building, and streaming parsing.

### 10. A 20-Question Self-Test

1. What problem does `GET /health` solve during local development?
2. Why does the frontend run on port `5174` while the backend runs on port `8081`?
3. Why is CORS needed in this project?
4. What does `credentials: 'include'` do in frontend fetch calls?
5. Why does the backend use an HttpOnly cookie for the session id?
6. What is the difference between authentication and authorization in this app?
7. Which table proves that conversations belong to a specific user?
8. Why are conversations and messages stored in separate tables?
9. What happens if a user tries to read another user's conversation messages?
10. Why does the Settings page avoid returning the saved API key to the frontend?
11. What does "OpenAI-compatible" mean for this mini app?
12. Which function builds the final provider request body for chat?
13. Why does non-streaming chat wait for the whole provider response before updating the assistant reply?
14. What is a streaming chunk?
15. Why does the backend join streamed chunks before saving the assistant message?
16. What are the three steps represented by RAG?
17. Why is keyword search weaker than semantic search?
18. What kind of prompt injection risk can an uploaded `.txt` file introduce?
19. Why is the current one-file backend good for early learning but weak for long-term maintenance?
20. What would be the first refactor you would do, and what risk would it reduce?

## Design Principles

1. Keep each stage small enough to explain.
2. Add one major product concept at a time.
3. Prefer visible behavior before deeper infrastructure.
4. Keep mini code understandable before splitting it into production-style layers.
5. Record parity gaps in `PARITY_CHECK.md`.
6. Study official source for concepts, but do not copy official implementation code.

## Next Architecture Refactors To Consider

These are learning directions, not immediate requirements:

1. Split backend routes into small modules: auth, conversations, chat, documents, settings.
2. Add a tiny migration pattern before the next schema change.
3. Split the frontend page into components: auth panel, sidebar, chat panel, document panel, settings panel.
4. Replace keyword RAG with embeddings only after the current RAG flow is easy to explain.
5. Upgrade streaming from plain text chunks to OpenAI-style SSE parsing after the simple stream is comfortable.

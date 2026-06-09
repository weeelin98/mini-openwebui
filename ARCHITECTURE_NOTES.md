# Architecture Notes

This file captures architecture decisions for the mini learning rebuild.

## Intended Shape

The project should eventually have two main parts:

```text
minopenwebui/
  frontend/    # SvelteKit app
  backend/     # FastAPI app
```

No app code has been created yet.

## Frontend Direction

- Framework: SvelteKit
- Responsibility: user interface, chat input, message display, settings UI, and calls to the backend
- Early goal: render a minimal chat page
- Later goal: support streaming responses and simple chat history

## Backend Direction

- Framework: FastAPI
- Responsibility: API routes, chat request handling, provider integration, streaming, and persistence when added
- Early goal: expose a health endpoint
- Later goal: expose chat endpoints that the frontend can call

## Planned Data Flow

```text
User
  -> SvelteKit frontend
  -> FastAPI backend
  -> mock response or model provider
  -> FastAPI backend
  -> SvelteKit frontend
  -> User
```

## Initial API Ideas

These are notes only, not implemented routes.

| Route | Purpose | Stage |
| --- | --- | --- |
| `GET /health` | Confirm the backend is running. | Backend Hello World |
| `POST /chat` | Send a message and receive a response. | Chat API Shape |
| `POST /chat/stream` | Stream assistant output. | Streaming Basics |

## Design Principles

1. Start with visible behavior before infrastructure.
2. Add only one new concept per stage when possible.
3. Keep APIs small and explicit.
4. Record differences from official Open WebUI in `PARITY_CHECK.md`.
5. Avoid adding a database until the chat request flow is already understood.

## Known Path Note

The current workspace is `C:\OpenWebui\minopenwebui`. The requested learning path was written as `C:\OpenWebui\miniopenwebui`. Resolve this naming mismatch before creating app folders if the exact path matters.


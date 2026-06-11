### Mini Open WebUI Learning Project

A small learning-oriented rebuild inspired by [Open WebUI](https://github.com/open-webui/open-webui).

This project is **not** a fork, replacement, or full reimplementation of Open WebUI. It is a simplified educational project built step by step to understand how a modern AI chat web application works.

The original Open WebUI project is a feature-rich, self-hosted AI interface with support for Docker deployment, Ollama, OpenAI-compatible APIs, and many advanced capabilities. This mini version focuses only on the core learning path: frontend, backend, API communication, chat flow, and gradual model integration.

### Why This Project Exists

The goal of this repository is to learn by rebuilding a simplified version of the core ideas behind Open WebUI.

Instead of asking an AI coding assistant to generate an entire application at once, this project is developed in small stages:

1. Build a minimal backend.
2. Build a minimal frontend.
3. Connect frontend and backend.
4. Add fake chat.
5. Add real model API integration.
6. Add streaming.
7. Add persistence.
8. Add authentication.
9. Add minimal RAG.

The emphasis is on understanding each step, not producing a production-ready clone.

### Original Inspiration

This project is inspired by:

- Original repository: [open-webui/open-webui](https://github.com/open-webui/open-webui)
- Official development guide: [Developing Open WebUI](https://docs.openwebui.com/getting-started/advanced-topics/development/)

Open WebUI’s official development documentation describes a local development setup with a SvelteKit frontend and a Python/FastAPI backend running side by side. This mini project uses the same broad architectural idea, but with a much smaller and more beginner-friendly implementation.

### Current Features

Current implemented learning stages:

- FastAPI backend
- `/health` endpoint
- SvelteKit frontend
- Frontend-to-backend health check
- Simple chat UI
- OpenAI-compatible chat API integration

Planned or future stages:

- Streaming chat responses
- SQLite conversation history
- User authentication
- Model settings page
- Minimal keyword-based RAG
- Comparison notes against the official Open WebUI source

### Tech Stack

#### Frontend

- SvelteKit
- Vite
- TypeScript / JavaScript
- npm

#### Backend

- Python 3.12
- FastAPI
- Uvicorn
- OpenAI-compatible API calls

#### Development Environment

This project was developed on Windows using PowerShell.

Recommended versions:

- Node.js 22+
- npm 10+
- Python 3.12
- Git

### Project Structure

```text
minopenwebui/
  backend/
    app/
      main.py
    requirements.txt

  frontend/
    src/
      routes/
        +page.svelte
    package.json
    vite.config.js
    svelte.config.js

  LEARNING_RULES.md
  PROGRESS.md
  PARITY_CHECK.md
  LEARNING_LOG.md
  ARCHITECTURE_NOTES.md
  README.md

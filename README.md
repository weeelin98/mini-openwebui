Mini Open WebUI Learning Project

A small learning-oriented rebuild inspired by Open WebUI.

This project is not a fork, replacement, or full reimplementation of Open WebUI. It is a simplified educational project built step by step to understand how a modern AI chat web application works.

The original Open WebUI project is a feature-rich, self-hosted AI interface with support for Docker deployment, Ollama, OpenAI-compatible APIs, and many advanced capabilities. This mini version focuses only on the core learning path: frontend, backend, API communication, chat flow, and gradual model integration.

Why This Project Exists

The goal of this repository is to learn by rebuilding a simplified version of the core ideas behind Open WebUI.

Instead of asking an AI coding assistant to generate an entire application at once, this project is developed in small stages:

Build a minimal backend.
Build a minimal frontend.
Connect frontend and backend.
Add fake chat.
Add real model API integration.
Add streaming.
Add persistence.
Add authentication.
Add minimal RAG.

The emphasis is on understanding each step, not producing a production-ready clone.

Original Inspiration

This project is inspired by:

Original repository: open-webui/open-webui
Official development guide: Developing Open WebUI

Open WebUI’s official development documentation describes a local development setup with a SvelteKit frontend and a Python/FastAPI backend running side by side. This mini project uses the same broad architectural idea, but with a much smaller and more beginner-friendly implementation.

Current Features

Current implemented learning stages:

FastAPI backend
/health endpoint
SvelteKit frontend
Frontend-to-backend health check
Simple chat UI
OpenAI-compatible chat API integration

Planned or future stages:

Streaming chat responses
SQLite conversation history
User authentication
Model settings page
Minimal keyword-based RAG
Comparison notes against the official Open WebUI source
Tech Stack
Frontend
SvelteKit
Vite
TypeScript / JavaScript
npm
Backend
Python 3.12
FastAPI
Uvicorn
OpenAI-compatible API calls
Development Environment

This project was developed on Windows using PowerShell.

Recommended versions:

Node.js 22+
npm 10+
Python 3.12
Git
Project Structure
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
Running the Project

This project uses two terminals: one for the backend and one for the frontend.

Backend

From the project root:

cd C:\OpenWebui\minopenwebui
.\.venv\Scripts\Activate.ps1

$env:OPENAI_API_BASE_URL="https://api.openai.com/v1"
$env:OPENAI_API_KEY="your-api-key-here"
$env:OPENAI_MODEL="gpt-4.1-mini"

python -m uvicorn backend.app.main:app --reload --port 8081

Then verify:

http://localhost:8081/health

Expected response:

{"status":"ok"}
Frontend

Open a second PowerShell terminal:

cd C:\OpenWebui\minopenwebui\frontend
npm install
npm run dev -- --port 5174

Then open:

http://localhost:5174
Environment Variables

The backend expects these environment variables:

OPENAI_API_BASE_URL
OPENAI_API_KEY
OPENAI_MODEL

Example:

$env:OPENAI_API_BASE_URL="https://api.openai.com/v1"
$env:OPENAI_API_KEY="your-api-key-here"
$env:OPENAI_MODEL="gpt-4.1-mini"

Do not commit real API keys to GitHub.

Git Ignore Notes

The repository should ignore local secrets and generated files:

.env
*.env
.venv/
venv/
__pycache__/
*.pyc
node_modules/
frontend/node_modules/
.DS_Store
Learning Workflow

Each stage should follow this process:

Explain the concept before coding.
List the files that will be changed.
Implement the smallest working version.
Run the project manually.
Verify the result in the browser or terminal.
Update progress notes.
Commit the stage to Git.
Compare the mini implementation with the official Open WebUI project.
Important Disclaimer

This is a learning project.

It is intentionally simplified and should not be used as a production AI platform. For a complete, maintained, feature-rich self-hosted AI interface, use the official Open WebUI project:

https://github.com/open-webui/open-webui

License and Attribution

This project is an independent educational rebuild inspired by Open WebUI.

Original project:

Open WebUI GitHub: https://github.com/open-webui/open-webui
Open WebUI documentation: https://docs.openwebui.com/

Please refer to the original Open WebUI repository for its license, documentation, and production usage guidance.

# Learning Rules

This project is a step-by-step rebuild of a simplified Open WebUI for learning.

## Project Context

- Official Open WebUI source: `C:\OpenWebui\open-webui`
- Learning project workspace in this thread: `C:\OpenWebui\minopenwebui`
- User-provided learning path note: `C:\OpenWebui\miniopenwebui`
- Shell: Windows PowerShell
- Intended frontend: SvelteKit
- Intended backend: FastAPI

The workspace folder currently available to Codex is `C:\OpenWebui\minopenwebui`. If the intended folder is `miniopenwebui`, rename or recreate the workspace before app code begins.

## Core Learning Constraints

1. Do not implement multiple stages at once.
2. Do not copy large sections of official Open WebUI code.
3. Use official Open WebUI as a parity reference, not as a blind source to duplicate.
4. Keep each stage small enough to understand fully before moving on.
5. Prefer minimal working implementations over production complexity.
6. Explain concepts before changing files.
7. Keep frontend and backend responsibilities clear.
8. Use Windows PowerShell commands.
9. Verify each stage manually before moving forward.
10. Commit after each completed stage.

## Required Format For Every Future Stage

Each future stage must include these sections:

1. Concept explanation
2. Files to modify
3. Minimal implementation
4. Exact commands to run
5. Expected output
6. Manual verification checklist
7. Git commit message suggestion
8. 3 comprehension questions

## Implementation Boundaries

- App code should not be added until the current stage explicitly calls for it.
- The frontend should eventually be built with SvelteKit.
- The backend should eventually be built with FastAPI.
- Avoid adding databases, auth, model providers, streaming, file uploads, or advanced settings until their stages arrive.
- When comparing with official Open WebUI, document what is intentionally omitted.

## Stage Completion Rule

A stage is complete only when:

- The concept has been explained.
- The listed files have been modified.
- The exact commands have been run or intentionally deferred.
- Expected output has been compared with actual output.
- Manual verification has passed.
- A commit message has been suggested.
- The comprehension questions have been answered or reviewed.


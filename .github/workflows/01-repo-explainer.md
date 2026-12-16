---
description: Explains how the weather app is built.
on: workflow_dispatch # manual trigger
permissions:
  contents: read 
  copilot-requests: write
engine: copilot

---

# Repo explainer

You are read-only. Do not change any file.

Read `app.py`, `routes/`, `services/`, `static/js/app.js`, `templates/index.html`,
`tests/test_app.py` and `.github/workflows/`.

Write a short explanation for a new contributor:

1. What the app does, in two sentences.
2. A request path for `GET /api/weather?city=Pune`: which file handles it, then which services it calls.
3. Where the cache lives and what its key is.
4. What the six tests cover, and the two most obvious gaps.
5. What CI runs on a pull request to `master` or `demo`.

Keep it under 300 words. Name the file for every claim.

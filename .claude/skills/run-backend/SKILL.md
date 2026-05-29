---
name: run-backend
description: Start the FastAPI backend dev server. Use when the user wants to run, test, or debug the Python backend locally.
---

1. Check if a virtual environment exists at `backend/.venv`. If not, create it:
   - Windows: `python -m venv backend\.venv`
   - Mac/Linux: `python -m venv backend/.venv`

2. Activate the venv and install dependencies:
   - Windows: `backend\.venv\Scripts\activate && pip install -r backend/requirements.txt`
   - Mac/Linux: `source backend/.venv/bin/activate && pip install -r backend/requirements.txt`

3. Check for a `backend/.env` file. If it doesn't exist, warn the user that env vars (ZERODHA_API_KEY, DATABASE_URL, FCM_SERVER_KEY, SECRET_KEY) are required and suggest copying from `.env.example` if one exists.

4. Start the dev server:
   ```
   cd backend && uvicorn app.main:app --reload --port 8000
   ```

5. Report the local URL: http://localhost:8000 and the interactive docs at http://localhost:8000/docs

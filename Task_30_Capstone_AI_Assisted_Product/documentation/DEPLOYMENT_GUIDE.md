# Deployment Guide (Task 30)

> **Honest Status:** This capstone application is **prepared for deployment** and verified locally via `pytest` and Flask smoke tests. It has **not** yet been deployed to a live cloud URL (`Live URL: [Pending deployment]`).

## 1. Production Preparation Checklist
- Use `requirements.txt` (`Flask==3.1.3`, `Werkzeug==3.1.9`, `python-dotenv==1.2.4`).
- Set environment variables in your hosting dashboard (never commit `.env`):
  - `FLASK_SECRET_KEY`: Cryptographically random 32+ byte secret
  - `DATABASE_PATH`: Path on persistent storage (e.g., `/data/student_planner.db`)
  - `SESSION_COOKIE_SECURE=true` (when served over HTTPS)
- Run using a production WSGI server rather than Flask's dev server:
  - Linux hosting (e.g., Render / Railway / Fly.io): `gunicorn app:app --bind 0.0.0.0:$PORT`
  - Windows server: `waitress-serve --port=5030 app:app`

## 2. Step-by-Step Deployment (e.g., Render Web Service)
1. Push your reviewed repository to GitHub.
2. Create a new **Web Service** pointing to `Task_30_Capstone_AI_Assisted_Product` as the root directory.
3. Set Build Command: `pip install -r requirements.txt && pip install gunicorn`
4. Set Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Add environment variables (`FLASK_SECRET_KEY`, `DATABASE_PATH`, `SESSION_COOKIE_SECURE=true`) and deploy.

## 3. Post-Deployment Verification Steps
- Open the live URL (`/`), register a test user, log out, log back in, add/edit/filter/delete a task, and verify HTTPS + cookie flags in browser DevTools.
- Record the real live URL in `README.md` only after verifying it works.

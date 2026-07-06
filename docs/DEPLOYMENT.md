# Deployment Guide

CareerPilot AI is built as a highly portable standard ASGI/SPA application.

## 1. Backend (FastAPI) Deployment

### Option A: Platform as a Service (Render, Heroku)
1. Set the Build Command: `pip install -r requirements.txt`
2. Set the Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Set the Environment Variables:
   - `DATABASE_URL` (Point to your managed PostgreSQL instance)
   - `SECRET_KEY` (Generate via `openssl rand -hex 32`)
   - `ENVIRONMENT=production`

### Option B: Docker (AWS EC2 / DigitalOcean)
A `Dockerfile` is provided for containerized deployments.
```bash
docker build -t careerpilot-api .
docker run -d -p 8000:8000 --env-file .env careerpilot-api
```

## 2. Frontend (React + Vite) Deployment

### Vercel / Netlify
1. Connect the GitHub repository.
2. Set the Root Directory to `frontend/`.
3. Set the Build Command to `npm run build`.
4. Set the Output Directory to `dist/`.
5. Ensure you add `VITE_API_URL` to point to your deployed backend URL.

## 3. Database Migration
When transitioning from SQLite (dev) to PostgreSQL (prod), ensure you run Alembic migrations (if added) or allow SQLAlchemy to `create_all()` on application startup.

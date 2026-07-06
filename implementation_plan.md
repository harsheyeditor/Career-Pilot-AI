# CareerPilot AI — Sprint 0: Project Foundation

## Overview
This plan scaffolds the **complete production-ready foundation** for CareerPilot AI based on `PROJECT_MEMORY.md`. Sprint 0 delivers a fully running monorepo with a live React frontend, live FastAPI backend, Docker support, and code quality tooling — **zero business logic**.

> [!IMPORTANT]
> Architecture is frozen per `PROJECT_MEMORY.md` Section 16. No deviations without approval.
> The database starts as **SQLite** for local development (Decision 006). Production migration to PostgreSQL is a future step.

---

## Assumptions

1. **Package manager**: `npm` for frontend (most universally available).
2. **Python env**: `venv` + `pip` for backend (standard, no extra installs needed).
3. **Database**: SQLite for dev (Decision 006 — simple local development).
4. **Vite** is used for the React frontend (modern standard, aligns with Section 153).
5. **shadcn/ui** will be initialized with the "New York" style and neutral color base.
6. **Docker** will use multi-stage builds for production readiness.
7. All placeholder pages will be functional routes with minimal UI — no business logic.

---

## Proposed Changes

### Root Structure

```
Career Pilot AI/
├── frontend/
├── backend/
├── datasets/
├── models/
├── knowledge_base/
├── notebooks/
├── reports/
├── docs/
├── scripts/
├── tests/
├── docker/
├── .gitignore
└── README.md
```

---

### Frontend (`frontend/`)

#### [NEW] Vite + React + TypeScript Project
Initialize with Vite. Install all required dependencies from Section 153.

**Dependencies:**
- `react`, `react-dom`
- `react-router-dom` (routing)
- `@tanstack/react-query` (data fetching)
- `react-hook-form` + `zod` + `@hookform/resolvers` (forms & validation)
- `framer-motion` (animations)
- `tailwindcss`, `autoprefixer`, `postcss`
- `shadcn/ui` (component library)
- `lucide-react` (icons)
- `axios` (HTTP client)

**Dev Dependencies:**
- `eslint`, `@typescript-eslint/*`, `eslint-plugin-react`
- `prettier`, `eslint-config-prettier`

**Pages (placeholder only):**
- `LandingPage` — Marketing/intro page
- `DashboardPage` — Main authenticated view
- `ProfilePage` — User profile
- `NotFoundPage` — 404

**Layout Components:**
- `Navbar` — Top navigation bar
- `Sidebar` — Left side navigation (for app views)
- `Footer` — Simple footer
- `AppLayout` — Authenticated layout wrapper (Navbar + Sidebar + content)

**Frontend Structure:**
```
frontend/src/
├── assets/
├── components/
│   └── ui/          (shadcn components)
├── hooks/
├── layouts/
│   ├── AppLayout.tsx
│   ├── Navbar.tsx
│   ├── Sidebar.tsx
│   └── Footer.tsx
├── pages/
│   ├── LandingPage.tsx
│   ├── DashboardPage.tsx
│   ├── ProfilePage.tsx
│   └── NotFoundPage.tsx
├── routes/
│   └── index.tsx
├── services/
│   └── api.ts
├── store/
├── styles/
│   └── globals.css
├── types/
│   └── index.ts
├── utils/
│   └── index.ts
└── main.tsx
```

---

### Backend (`backend/`)

#### [NEW] FastAPI Project Structure

**Dependencies (requirements.txt):**
- `fastapi`
- `uvicorn[standard]`
- `sqlalchemy`
- `pydantic`
- `pydantic-settings`
- `python-dotenv`
- `alembic` (for future migrations — set up now)

**Dev Dependencies (requirements-dev.txt):**
- `ruff`
- `black`
- `isort`
- `pytest`
- `httpx` (for testing FastAPI)

**Endpoints (Sprint 0 only):**
| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Root — welcome message |
| `GET` | `/health` | Health check |
| `GET` | `/api/v1/status` | API versioned status |

All responses follow the standard format:
```json
{
  "success": true,
  "message": "...",
  "data": {},
  "errors": []
}
```

**Backend Structure:**
```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── status.py
│   ├── core/
│   │   ├── config.py
│   │   └── logging.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── session.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── profile.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── response.py
│   ├── repositories/
│   │   └── __init__.py
│   ├── services/
│   │   └── __init__.py
│   ├── ml/
│   │   └── __init__.py
│   ├── knowledge/
│   │   └── __init__.py
│   ├── utils/
│   │   └── __init__.py
│   ├── middleware/
│   │   └── __init__.py
│   └── main.py
├── tests/
│   └── test_health.py
├── .env.example
├── .env
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
└── README.md
```

---

### Database — Users & Profiles Tables

Two SQLAlchemy models only (no business logic):

**`users` table:**
- `id`, `email`, `hashed_password`, `is_active`, `created_at`, `updated_at`

**`profiles` table:**
- `id`, `user_id` (FK), `full_name`, `current_role`, `experience_years`, `current_salary`, `location`, `created_at`, `updated_at`

---

### Docker (`docker/`)

- `docker/frontend/Dockerfile` — Multi-stage Vite build
- `docker/backend/Dockerfile` — Multi-stage FastAPI build
- `docker-compose.yml` at root — Orchestrates both services

---

### Documentation (`docs/`)

- `docs/architecture.md` — Architecture overview
- `docs/api.md` — API documentation for Sprint 0 endpoints
- `docs/setup.md` — Dev environment setup

---

### Root Files

- `README.md` — Full project README with setup instructions
- `.gitignore` — Covers Python, Node, and environment files

---

## Verification Plan

### Automated Tests
- `cd backend && pytest tests/` — Health endpoint test

### Manual Verification
1. `cd frontend && npm run dev` → React app loads at `http://localhost:5173`
2. `cd backend && uvicorn app.main:app --reload` → FastAPI runs at `http://localhost:8000`
3. `http://localhost:8000/docs` → Swagger UI displays all 3 endpoints
4. `http://localhost:8000/health` → Returns `{"success": true, ...}`
5. All 4 pages render without errors (Landing, Dashboard, Profile, NotFound)
6. React Router navigation works between pages

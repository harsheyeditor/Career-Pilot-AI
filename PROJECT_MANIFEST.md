# CareerPilot AI — Project Manifest

> This file is the **living contract** of CareerPilot AI.
> Update this file at the start of every sprint.

---

## Current State

| Field | Value |
|---|---|
| **Status** | Active Development |
| **Current Sprint** | Sprint 0.1 — Repository Foundation |
| **Current Version** | 0.1.0 |
| **Architecture** | Frozen |
| **Backend** | FastAPI + SQLite (dev) |
| **Frontend** | React + TypeScript + Vite + TailwindCSS |
| **AI Engine** | Not yet implemented |
| **Knowledge Engine** | Not yet implemented |
| **Current Goal** | Professional dev environment & quality gates |
| **Next Sprint** | Sprint 1 — Database + Auth + Profile |
| **Blocked Items** | None |
| **Last Updated** | July 2026 |

---

## Sprint History

| Sprint | Name | Status | Completed |
|--------|------|--------|-----------|
| 0.1 | Repository Foundation & Quality Gates | ✅ Done | July 2026 |

---

## Major Architecture Decisions

| ID | Decision | Reason |
|----|----------|--------|
| D-001 | FastAPI for backend | High performance + automatic Swagger docs |
| D-002 | React + TypeScript for frontend | Modern frontend with strong typing |
| D-003 | Explainable AI (XAI) | Every prediction must have reasoning — transparency |
| D-004 | Separate ML from Knowledge Engine | Better maintainability and explainability |
| D-005 | JSON Knowledge Base | Easy editing + version control |
| D-006 | SQLite in development | Simple local dev; PostgreSQL in production |
| D-007 | Modular Monolith | Scalable architecture that can split into microservices later |
| D-008 | Repository Pattern | Loose coupling between services and database |
| D-009 | Engines architecture | `career_engine`, `salary_engine`, etc. — memorable + correct |
| D-010 | `shared/` package | Prevents type duplication between frontend and backend |

---

## Architecture Principles (Frozen)

- **High Cohesion** — Every module has one responsibility
- **Low Coupling** — Modules communicate only through defined interfaces
- **Separation of Concerns** — Routes, Services, Engines, Repositories are distinct
- **Explainability First** — No number is shown without reasoning
- **Feature-First Development** — Features own their full stack

---

## Non-Goals (Version 1)

- Resume Parser
- LinkedIn Integration
- GitHub Analysis
- Live Job Market APIs
- AI Chat Assistant
- Interview Coach
- Multi-domain Careers (Version 2)

---

## Tech Stack

```
Frontend:   React 18 + TypeScript + Vite + TailwindCSS + shadcn/ui
Backend:    FastAPI + SQLAlchemy + Pydantic + Alembic
Database:   SQLite (dev) → PostgreSQL (prod)
ML:         scikit-learn + XGBoost (Sprint 2)
Quality:    ESLint + Prettier + Ruff + Black + isort + pytest
CI/CD:      GitHub Actions
Docker:     Multi-stage builds (dev + prod)
```

---

## Version Roadmap

| Version | Target | Description |
|---------|--------|-------------|
| 0.1.0 | Current | Repository foundation + quality gates |
| 0.2.0 | Sprint 1 | Authentication + Profile |
| 0.3.0 | Sprint 2 | ML pipeline + models |
| 0.4.0 | Sprint 3 | Recommendation engine |
| 0.5.0 | Sprint 4 | Backend APIs complete |
| 0.6.0 | Sprint 5 | Frontend dashboard |
| 1.0.0 | Sprint 7 | Production release |

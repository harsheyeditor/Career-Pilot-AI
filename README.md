# CareerPilot AI 🚀

> **An Explainable AI-Powered Career Intelligence Platform**

[![CI](https://github.com/yourusername/careerpilot-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/careerpilot-ai/actions)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Status](https://img.shields.io/badge/status-production-ready-green)

---

## 📖 Project Overview

CareerPilot AI is an advanced Career Intelligence Platform designed to help students and professionals navigate their career journeys. It leverages Machine Learning and a deterministic Knowledge Base to analyze current skills, predict salaries, identify best-fit roles, and dynamically generate personalized learning roadmaps.

## 🎯 Problem Statement

Navigating a career path in tech is overwhelming. Job descriptions are bloated, expected salaries are opaque, and learners don't know exactly what to learn next to maximize their ROI. CareerPilot AI solves this by simulating the exact impact of learning specific skills on a user's employability and salary potential.

## ✨ Features

- **Career DNA Radar**: Visual analysis of 5 core competencies (Programming, Data, Cloud, ML, DevOps).
- **Salary Predictor**: ML-powered salary predictions with dynamic Confidence Scores.
- **Role Matching**: Algorithmic pairing of user DNA to the best-fit job role.
- **ROI Recommendation Engine**: Prioritizes skills using an advanced formula `(Impact * Demand * Alignment * Efficiency) / Difficulty`.
- **Career Simulator**: See what happens to your salary and readiness *if* you learn a specific skill.
- **Dynamic Decision Tree**: Compares alternative career paths based on user baseline.

---

## 🏛️ Architecture

```mermaid
graph TD
    A[Frontend React + TypeScript] -->|REST API| B(FastAPI Backend)
    B --> C{Orchestration Layer}
    C --> D[ML Engine]
    C --> E[Knowledge Base Engine]
    D -->|Salary, Job Match| F[Explainability Engine]
    E -->|Roles, Skills Graph| G[Recommendation Engine]
    F & G --> H[Career Intelligence Report]
    H --> A
```

## 🛠️ Tech Stack

**Frontend:**
- React 18, TypeScript, Vite
- TailwindCSS, shadcn/ui, Framer Motion
- Recharts (Data Visualization)

**Backend:**
- Python 3.11+, FastAPI
- SQLAlchemy, SQLite (Dev)
- Scikit-Learn (Machine Learning)
- NetworkX (Skill Graph Traversal)

---

## 📂 Folder Structure

```
Career Pilot AI/
├── backend/
│   ├── app/                 # FastAPI routes, models, engines
│   ├── knowledge_base/      # Roles & Skills JSON definitions
│   └── tests/               # Pytest suite
├── frontend/
│   ├── src/                 # React components, pages, design system
│   └── public/              # Static assets
├── datasets/                # Raw & cleaned datasets + metadata
├── models/                  # Trained serialized ML models
└── docs/                    # Architecture, API, ML pipelines
```

---

## ⚙️ Installation & Run

### Prerequisites
- Python 3.11+
- Node.js 18+

### 1. Run Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2. Run Frontend
```bash
cd frontend
npm install
npm run dev
```

### 3. Environment Variables
Create a `.env` in the `backend/` directory:
```ini
ENVIRONMENT=development
DATABASE_URL=sqlite:///./careerpilot.db
SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 📚 Documentation

Detailed documentation can be found in the `docs/` directory:
- [Architecture](docs/ARCHITECTURE.md)
- [API Documentation](docs/API.md)
- [AI & ML Pipeline](docs/AI_PIPELINE.md)
- [Datasets](docs/DATASETS.md)
- [Demo Script](docs/DEMO_SCRIPT.md)

---

## 🖼️ Screenshots

*(Add screenshots to `docs/screenshots/`)*
- `landing.png`
- `dashboard.png`
- `recommendations.png`

---

## 🔮 Future Scope

- **Real-time Job Scraper**: Integrate with LinkedIn API to fetch live job postings based on missing skills.
- **GenAI Resume Builder**: Use LLMs to auto-generate a tailored resume based on the Career DNA.
- **Mock Interview Simulator**: Audio-based interview preparation for the recommended role.

---

## 🤝 Contributors

- **Harsh Sharma** - Lead Developer & Architect

## 📜 License

Private Educational License — CareerPilot AI, 2026

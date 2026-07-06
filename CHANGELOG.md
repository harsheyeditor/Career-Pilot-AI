# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0-alpha] - 2026-07-05
### Added
- **Authentication System**: Secure JWT-based login and registration using `bcrypt` password hashing.
- **Multidimensional User Profiles**: Capture personal, academic, professional, and granular skill data to establish a user's "Career DNA".
- **ML Feature Store**: Fully decoupled Scikit-Learn preprocessing pipeline to automatically handle categorical encoding and scaling.
- **Salary Prediction Model**: Random Forest regressor trained on 10,000+ synthetic records to estimate realistic LPA.
- **Job Match Model**: Random Forest classifier predicting the top 3 job fits based on the user's skill set.
- **5 Intelligence Engines**:
  - `Career Score Engine`: Computes Readiness (0-100) using role-specific weighted dimensions.
  - `Skill Gap Engine`: Set-theory diffs current skills against target role requirements.
  - `Recommendation Engine`: Ranks missing skills based on a proprietary ROI (Return on Investment) formula.
  - `Roadmap Engine`: Generates a chronological, dependency-aware weekly learning syllabus.
  - `Explainability Engine (XAI)`: Exposes Scikit-Learn feature importances as human-readable rationales.
- **Career Comparison Mode**: Side-by-side comparative analysis (salary, difficulty, skill overlap, transition paths) of any two careers.
- **Intelligence Orchestrator**: High-performance `/report/{id}` endpoint leveraging Python's `@lru_cache` to simultaneously run all engines and models.
- **React Dashboard**: Animated, responsive frontend using Vite, TailwindCSS, shadcn/ui, Recharts, and Framer Motion.
- **PDF Reports**: One-click generation of comprehensive career reports using `html2pdf.js`.

### Changed
- Transitioned repository from a sprint-based prototype into a professional Release Lifecycle.

### Removed
- `node_modules`, `dist`, `.venv`, and cache directories permanently stripped for pristine archiving.

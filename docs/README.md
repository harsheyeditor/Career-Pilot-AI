# CareerPilot AI

**An Explainable Career Intelligence Platform**

CareerPilot AI bridges the gap between static career advice and personalized, data-driven intelligence. By leveraging a custom Machine Learning pipeline (Random Forest) and five proprietary Intelligence Engines (Readiness, Gap, ROI, Roadmap, XAI), the platform analyzes a user's multidimensional "Career DNA" to provide highly actionable, explainable career guidance.

## Key Features
- **Predictive ML Models**: Estimates realistic salary brackets and top job matches based on multidimensional skill inputs.
- **Explainable AI (XAI)**: Generates human-readable rationales justifying every prediction, score, and recommendation.
- **Intelligence Orchestration**: Dynamically orchestrates 5 engines to analyze skill gaps, calculate Career Readiness (0-100), and rank recommended skills by Return on Investment (ROI).
- **Dependency-Aware Roadmaps**: Generates chronological learning paths respecting prerequisites and user time constraints.
- **Career Comparison**: Compare any two roles side-by-side to understand salary differences, skill overlaps, and transition difficulties.

## Documentation Index
- [Architecture Overview](ARCHITECTURE.md): Details the 3-tier architecture and modular engines.
- [AI Pipeline](AI_PIPELINE.md): Explains the ML models, Scikit-Learn Feature Store, and Explainability algorithms.
- [API Reference](API.md): Comprehensive guide to the FastAPI endpoints.
- [Database Schema](DATABASE.md): SQLite schema and SQLAlchemy ORM structures.
- [Datasets Metadata](DATASETS.md): Metadata for the synthetic data driving the ML pipelines.
- [Project Memory](PROJECT_MEMORY.md): The historical development log and constraint tracking.

## Stack
- **Frontend**: React, TypeScript, Vite, TailwindCSS, shadcn/ui, Recharts, Framer Motion
- **Backend**: Python, FastAPI, SQLAlchemy, SQLite
- **AI/Data**: Scikit-Learn, Pandas, NumPy

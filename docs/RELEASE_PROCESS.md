# CareerPilot AI — Release Lifecycle

CareerPilot AI follows a professional release engineering lifecycle to ensure that the platform transitions smoothly from experimental feature development to robust production deployment.

## The Roadmap

### 1. Release Alpha (Current)
The Alpha release marks the feature-freeze of the core product. All foundational engines are present and functional. The primary goal of the Alpha phase is architectural validation.
- **Focus**: Core stability, verifying ML inference speed, and ensuring the orchestration API returns payloads correctly.
- **Audience**: Internal developers and academic examiners.

### 2. Internal Testing
Before moving to Beta, the Alpha build undergoes rigorous testing.
- **Integration Tests**: FastAPI `TestClient` scripts verify error handling and 500 traps.
- **UI Tests**: Vitest executes DOM assertions to verify component rendering (e.g., `CareerTimeline`).
- **Data Validation**: Model metrics (F1 score, MAE) are evaluated against baseline benchmarks.

### 3. Release Beta
The Beta release is deployed to a staging environment (e.g., via Docker Compose) and opened to a select group of pilot users.
- **Focus**: User Experience (UX), uncovering edge cases in the Career DNA profiles, and gathering feedback on the AI recommendations.
- **Audience**: Limited external users.

### 4. Bug Fixes & Hardening
No new features are added. The team triages Jira/GitHub issues reported during the Beta phase.
- Priority is given to security patches (JWT vulnerabilities), performance bottlenecks (N+1 queries), and UI glitches on mobile viewports.

### 5. Release Candidate (RC)
The Release Candidate is the final build proposed for production. If no critical bugs emerge during the RC testing window, this exact artifact (Docker image) is promoted to production.

### 6. Production Release (v1.0.0)
The platform goes live. Semantic versioning dictates that subsequent bug fixes will be pushed as `v1.0.1`, minor features as `v1.1.0`, and major breaking changes as `v2.0.0`.

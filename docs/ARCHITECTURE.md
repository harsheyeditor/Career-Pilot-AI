# System Architecture

CareerPilot AI operates on a highly decoupled, pipeline-driven architecture.

```mermaid
graph TD
    UI[Frontend Client: React + TypeScript]
    
    subgraph FastAPI Backend
        API[API Router Layer]
        
        subgraph Core Engines
            IE[Career Intelligence Engine]
            FE[Feature Store & Encoding]
        end
        
        subgraph Machine Learning
            SM[Salary Prediction Model]
            JM[Job Match Model]
            XAI[Explainability Engine]
        end
        
        subgraph Knowledge Graph
            RE[ROI Recommendation Engine]
            RM[Roadmap Graph Traversal]
            FEAS[Feasibility Simulator]
        end
    end
    
    DB[(SQLite/PostgreSQL)]
    KB[(JSON Knowledge Base)]
    
    UI -->|REST JSON| API
    API --> IE
    IE --> DB
    IE --> KB
    IE --> FE
    
    FE --> SM
    FE --> JM
    SM --> XAI
    JM --> XAI
    
    KB --> RE
    KB --> RM
    IE --> FEAS
```

## Data Flow
1. User submits profile data via the Frontend.
2. The FastAPI `profiles` router saves raw data to the Database.
3. The `CareerIntelligenceEngine` is invoked.
4. The **Feature Store** extracts categorical and numerical features, transforming them into a standardized vector.
5. The **Machine Learning Engine** predicts the salary and job match.
6. The **Explainability Engine (XAI)** extracts feature importances and translates them into natural language reasons.
7. The **Knowledge Base Engine** evaluates missing skills against the required DNA of the target role.
8. The **ROI Calculator** ranks missing skills.
9. The **Graph Engine** topologically sorts the learning path into a dependency-aware Roadmap.
10. A unified JSON report is returned to the Frontend for rendering.

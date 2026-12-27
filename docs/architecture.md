# StudySlot: Architecture and Design (planned)

## 1. System context and use cases
```mermaid
flowchart LR
  S([Student]) --> U1(Register and log in)
  S --> U2(Manage courses, timetable, study hours)
  S --> U3(Manage tasks)
  S --> U4(Generate and view plan)
  S --> U5(Mark session and replan)
  S --> U6(Export .ics)
  U6 -. file .-> C[External calendar app]
```

## 2. Containers
```mermaid
flowchart LR
  B[Browser: HTML, CSS, JS] -- JSON over HTTPS --> A[FastAPI: auth, REST API]
  A --> P[Scheduler module: pure Python]
  A --> D[(SQLite)]
```

## 3. Data model
```mermaid
erDiagram
  USER ||--o{ COURSE : owns
  USER ||--o{ CLASS_SLOT : has
  USER ||--o{ AVAILABILITY : sets
  USER ||--o{ TASK : owns
  COURSE o|--o{ TASK : groups
  TASK ||--o{ SESSION : "split into"
  USER { int id PK
         string email UK
         string password_hash }
  COURSE { int id PK
           int user_id FK
           string title }
  CLASS_SLOT { int id PK
               int user_id FK
               int weekday
               time starts
               time ends }
  AVAILABILITY { int id PK
                 int user_id FK
                 int weekday
                 time starts
                 time ends }
  TASK { int id PK
         int user_id FK
         int course_id FK
         string title
         datetime deadline
         int effort_units
         int priority }
  SESSION { int id PK
            int task_id FK
            datetime starts
            string status }
```

## 4. Plan generation
```mermaid
sequenceDiagram
  Browser->>API: POST /plan
  API->>DB: load timetable, hours, tasks, completed sessions
  API->>Scheduler: remaining tasks, free future slots
  Scheduler-->>API: plan, missing units
  API->>DB: replace future planned sessions (one transaction)
  API-->>Browser: sessions and overload warnings
```

## 5. Deployment
```mermaid
flowchart LR
  B[Student browser] --> H
  subgraph H[Host with Docker]
    A[App container: FastAPI and static files] --> V[(Volume: SQLite file)]
  end
```

## 6. Main API
POST /register, /login, /logout; CRUD /courses, /classes, /availability, /tasks; POST /plan; GET /plan?week=; PATCH /sessions/{id}; GET /plan.ics

## ADR-01: EDF with priority-based admission
- Context: the plan must meet deadlines and explain overload.
- Decision: priority selects the work that fits; EDF orders it.
- Alternatives: priority-first ordering (can miss urgent deadlines); first-come, first-served (ignores deadlines); an optimisation solver (harder to explain).
- Consequences: deterministic and explainable; work is front-loaded and daily load is not balanced.

## ADR-02: SQLite
- Context: small MVP, simple reproducible deployment.
- Decision: one SQLite file on a Docker volume.
- Alternative: PostgreSQL (needs a separate server).
- Consequences: easy setup; limited concurrent writes.

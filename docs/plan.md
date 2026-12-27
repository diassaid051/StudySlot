# StudySlot: Project Plan, Effort Estimate and Risk Register

## 1. Effort estimate (work breakdown, hours)
Assumed rate: 3,000 KZT per hour (notional).

| Work package | Artur | Ibrahim | Total |
|---|---|---|---|
| Requirements and design | 20 | 20 | 40 |
| Scheduling algorithm | 40 | 5 | 45 |
| Backend, database, authentication | 25 | 30 | 55 |
| Frontend | 10 | 50 | 60 |
| Testing and security | 20 | 15 | 35 |
| CI, Docker, deployment | 5 | 15 | 20 |
| Evaluation and pilot | 20 | 5 | 25 |
| Documentation and defence | 10 | 10 | 20 |
| **Total** | **150** | **150** | **300** |

Base cost: 300 h × 3,000 = 900,000 KZT.

## 2. Sprint plan
| Sprint | Weeks | Goal | Milestone | Hours |
|---|---|---|---|---|
| 1 | 1–2 | Problem, related work, repository | PA1 | 60 |
| 2 | 3–4 | SRS, design, PoC, thin end-to-end | PA2 | 60 |
| 3 | 5–6 | Core workflow, priority features, CI | MTR, PA3 | 60 |
| 4 | 7–8 | Tests, security, pilot, evaluation | PA4 | 60 |
| 5 | 9–10 | Deployment, report, slides | ETR | 60 |

## 3. Risk register
Expected loss = probability × impact hours × 3,000 KZT.

| ID | Risk | P | Impact, h | Expected loss, KZT | Owner | Response |
|---|---|---|---|---|---|---|
| R1 | Backend or frontend takes longer than estimated | 0.5 | 30 | 45,000 | Ibrahim | Build Must items first; drop Should items if late |
| R2 | Scheduler does not beat baselines on peak daily load | 0.6 | 16 | 28,800 | Artur | Test early; add a daily cap |
| R3 | A team member is unavailable | 0.2 | 40 | 24,000 | Both | Code review and shared knowledge |
| R4 | Authorization defect exposes user data | 0.2 | 15 | 9,000 | Ibrahim | Authorization tests in CI |
| R5 | Deployment fails on a clean machine | 0.3 | 10 | 9,000 | Ibrahim | Docker; early clean-environment check |
| R6 | Fewer than 5 pilot users | 0.3 | 8 | 7,200 | Artur | Invite students in week 5 |
| R7 | Development environment problems | 0.2 | 8 | 4,800 | Both | Pin versions; document setup |

Total expected loss (contingency reserve): **127,800 KZT** (about 43 h, 14% of base cost).
Budget with reserve: **1,027,800 KZT**. Risks are reviewed at the end of each sprint.

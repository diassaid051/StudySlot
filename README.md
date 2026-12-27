# StudySlot
A web-based study planner that distributes study tasks across free time.

**Team:** Artur Kupzhassarov, Ibrahim Nygyman. Capstone Project, Astana IT University.

## Current state
- Works: add tasks, generate a plan, see overload warnings.
- Limits: study hours are fixed at 18:00–22:00; tasks are not saved.
- Planned: registration, database, timetable, replanning, .ics export.

## Run
Requires Git and Python 3.13 (commands for Git Bash on Windows).

    git clone https://github.com/diassaid051/StudySlot.git
    cd StudySlot
    py -3.13 -m venv .venv
    source .venv/Scripts/activate
    python -m pip install -r requirements.txt
    python -m uvicorn app:app --reload

Open http://127.0.0.1:8000. Stop with Ctrl+C.

## Test
    python -m pytest

## Documents
- [Architecture](docs/architecture.md)
- [Plan and risks](docs/plan.md)
- [AI use log](docs/ai-log.md)

## Responsibilities
- Artur: requirements, scheduling algorithm, unit tests, evaluation.
- Ibrahim: web interface, authentication, deployment, CI.

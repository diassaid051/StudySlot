"""Thin end-to-end slice: tasks from the browser -> scheduler -> plan."""
from datetime import datetime, time, timedelta
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, NaiveDatetime

from scheduler import Task, free_slots, schedule

app = FastAPI(title="StudySlot")
# Fixed for this slice: study hours 18:00-22:00 every day, no classes yet
AVAILABLE = {day: [(time(18), time(22))] for day in range(7)}


class TaskIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    deadline: NaiveDatetime
    hours: float = Field(gt=0, le=100, multiple_of=0.5)
    priority: int = Field(ge=1, le=3)


@app.get("/")
def index():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.post("/api/plan")
def make_plan(items: list[TaskIn]):
    now = datetime.now()
    if not items or len(items) > 50:
        raise HTTPException(422, "Send from 1 to 50 tasks")
    if any(not now < i.deadline < now + timedelta(days=180) for i in items):
        raise HTTPException(422, "Deadline must be within the next 180 days")
    tasks = [Task(str(n), i.deadline, int(i.hours * 2), i.priority)
             for n, i in enumerate(items)]
    days = (max(i.deadline for i in items).date() - now.date()).days + 1
    slots = [s for s in free_slots(now.date(), days, AVAILABLE, {}) if s >= now]
    plan, missing = schedule(tasks, slots)
    return {
        "sessions": [{"start": s.isoformat(), "title": items[int(i)].title}
                     for s, i in plan],
        "missing": [{"title": items[int(i)].title, "hours": u / 2}
                    for i, u in missing.items()],
    }

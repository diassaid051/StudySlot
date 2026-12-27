"""StudySlot proof of concept: EDF scheduling with overload detection."""
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta

SLOT = timedelta(minutes=30)


@dataclass(frozen=True)
class Task:
    id: str
    deadline: datetime
    units: int          # remaining effort in 30-minute units
    priority: int = 1   # higher = more important


def free_slots(start: date, days: int, available, classes, daily_cap=None):
    """available / classes: {weekday 0-6: [(start_time, end_time), ...]}"""
    result = []
    for offset in range(days):
        day = start + timedelta(days=offset)
        found = set()
        for begin, end in available.get(day.weekday(), []):
            t = datetime.combine(day, begin)
            while t + SLOT <= datetime.combine(day, end):
                busy = any(
                    t < datetime.combine(day, e) and t + SLOT > datetime.combine(day, s)
                    for s, e in classes.get(day.weekday(), [])
                )
                if not busy:
                    found.add(t)
                t += SLOT
        result.extend(sorted(found)[:daily_cap])
    return result


def schedule(tasks, slots):
    """Return (plan, missing): plan = [(slot_start, task_id)], missing = {task_id: units}."""
    slots = sorted(slots)
    capacity = {t.deadline: sum(s + SLOT <= t.deadline for s in slots) for t in tasks}
    demand = dict.fromkeys(capacity, 0)  # admitted units due by each deadline
    admitted, missing = {}, {}

    # 1. Admission: priority decides who gets hours when not everything fits.
    for task in sorted(tasks, key=lambda t: (-t.priority, t.deadline, t.id)):
        spare = min(capacity[d] - demand[d] for d in capacity if d >= task.deadline)
        units = max(0, min(task.units, spare))
        admitted[task.id] = units
        if units < task.units:
            missing[task.id] = task.units - units
        for d in demand:
            if d >= task.deadline:
                demand[d] += units

    # 2. Placement: earliest deadline first.
    order = sorted(tasks, key=lambda t: (t.deadline, -t.priority, t.id))
    plan = []
    for slot in slots:
        for task in order:
            if admitted[task.id] and slot + SLOT <= task.deadline:
                plan.append((slot, task.id))
                admitted[task.id] -= 1
                break
    return plan, missing

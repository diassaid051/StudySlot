import random
from datetime import date, datetime, time, timedelta

from scheduler import SLOT, Task, free_slots, schedule

MON = date(2027, 1, 11)
AVAILABLE = {d: [(time(18), time(22))] for d in range(7)}  # 8 units a day


def due(days, hour=23):
    return datetime.combine(MON + timedelta(days=days), time(hour))


def test_classes_and_daily_cap_are_respected():
    classes = {0: [(time(18), time(19, 15))]}
    slots = free_slots(MON, 1, AVAILABLE, classes, daily_cap=3)
    assert [s.time() for s in slots] == [time(19, 30), time(20), time(20, 30)]


def test_earlier_deadline_goes_first_despite_priority():
    slots = free_slots(MON, 2, AVAILABLE, {})
    plan, missing = schedule([Task("late", due(1), 8, 3), Task("soon", due(0), 8, 1)], slots)
    assert not missing
    assert [t for _, t in plan] == ["soon"] * 8 + ["late"] * 8


def test_overload_favours_priority_and_reports_shortfall():
    slots = free_slots(MON, 1, AVAILABLE, {})
    plan, missing = schedule([Task("low", due(0), 6, 1), Task("high", due(0), 6, 3)], slots)
    assert missing == {"low": 4}
    assert sum(t == "high" for _, t in plan) == 6


def test_random_scenarios_keep_invariants():
    rng = random.Random(1)
    slots = free_slots(MON, 14, AVAILABLE, {})
    for _ in range(500):
        tasks = [Task(str(i), due(rng.randrange(14), rng.randrange(17, 24)),
                      rng.randrange(1, 20), rng.randrange(1, 4)) for i in range(8)]
        plan, missing = schedule(tasks, slots)
        assert len({s for s, _ in plan}) == len(plan)  # no double booking
        for t in tasks:
            placed = [s for s, i in plan if i == t.id]
            assert len(placed) + missing.get(t.id, 0) == t.units
            assert all(s + SLOT <= t.deadline for s in placed)
        # feasible set (demand fits at every deadline) => nothing is missing
        feasible = all(
            sum(x.units for x in tasks if x.deadline <= t.deadline)
            <= sum(s + SLOT <= t.deadline for s in slots) for t in tasks)
        assert feasible == (not missing)

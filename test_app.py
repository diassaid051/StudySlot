from datetime import datetime, timedelta

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def task(days, hours):
    deadline = (datetime.now() + timedelta(days=days)).isoformat()
    return {"title": "Report", "deadline": deadline, "hours": hours, "priority": 2}


def test_page_opens():
    assert "StudySlot" in client.get("/").text


def test_plan_places_all_hours():
    data = client.post("/api/plan", json=[task(5, 3)]).json()
    assert len(data["sessions"]) == 6 and not data["missing"]


def test_overload_is_reported():
    assert client.post("/api/plan", json=[task(2, 50)]).json()["missing"]


def test_past_deadline_is_rejected():
    assert client.post("/api/plan", json=[task(-1, 1)]).status_code == 422

def test_zero_effort_is_rejected():
    assert client.post("/api/plan", json=[task(2, 0)]).status_code == 422


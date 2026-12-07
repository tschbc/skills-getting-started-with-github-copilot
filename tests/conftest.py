from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_activities():
    original_activities = deepcopy(activities)
    yield
    activities.clear()
    activities.update(original_activities)


@pytest.fixture
def robotics_activity():
    name = "Robotics & AI"
    email = "student+robotics@mergington.edu"
    other_email = "other@mergington.edu"
    activities[name] = {
        "description": "Robotics",
        "schedule": "Fridays",
        "max_participants": 3,
        "participants": [email, other_email],
    }
    return name, email, other_email

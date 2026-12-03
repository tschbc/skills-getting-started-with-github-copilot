import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activity_name = "Robotics & AI"
        self.email = "student+robotics@mergington.edu"
        self.other_email = "other@mergington.edu"
        self.activities_patch = patch.dict(
            activities,
            {
                self.activity_name: {
                    "description": "Robotics",
                    "schedule": "Fridays",
                    "max_participants": 3,
                    "participants": [self.email, self.other_email],
                }
            },
            clear=True,
        )
        self.activities_patch.start()
        self.addCleanup(self.activities_patch.stop)
        self.client = TestClient(app)

    def test_unregister_removes_only_the_requested_participant(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/signup", params={"email": self.email}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["message"], f"Unregistered {self.email} from {self.activity_name}")
        activity = self.client.get("/activities").json()[self.activity_name]
        self.assertEqual(activity["participants"], [self.other_email])

    def test_unregister_missing_participant_does_not_change_activity(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/signup", params={"email": "absent@mergington.edu"}
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Participant not signed up for this activity")
        self.assertEqual(activities[self.activity_name]["participants"], [self.email, self.other_email])

    def test_unregister_missing_activity(self):
        response = self.client.delete("/activities/Unknown/signup", params={"email": self.email})

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Activity not found")
        self.assertEqual(activities[self.activity_name]["participants"], [self.email, self.other_email])


if __name__ == "__main__":
    unittest.main()

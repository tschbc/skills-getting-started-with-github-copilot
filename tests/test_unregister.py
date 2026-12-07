from src.app import activities


def test_unregister_removes_only_the_requested_participant(client, robotics_activity):
    # Arrange
    activity_name, email, other_email = robotics_activity

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from {activity_name}"
    activity = client.get("/activities").json()[activity_name]
    assert activity["participants"] == [other_email]


def test_unregister_missing_participant_does_not_change_activity(client, robotics_activity):
    # Arrange
    activity_name, email, other_email = robotics_activity
    absent_email = "absent@mergington.edu"

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": absent_email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not signed up for this activity"
    assert activities[activity_name]["participants"] == [email, other_email]


def test_unregister_missing_activity(client, robotics_activity):
    # Arrange
    _, email, other_email = robotics_activity

    # Act
    response = client.delete(
        "/activities/Unknown/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert activities["Robotics & AI"]["participants"] == [email, other_email]


def test_unregister_requires_email_query_parameter(client, robotics_activity):
    # Arrange
    activity_name, email, other_email = robotics_activity

    # Act
    response = client.delete(f"/activities/{activity_name}/signup")

    # Assert
    assert response.status_code == 422
    assert activities[activity_name]["participants"] == [email, other_email]

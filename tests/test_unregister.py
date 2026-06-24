from urllib.parse import quote


def test_unregister_participant_succeeds(client):
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"
    unregister_url = f"/activities/{quote(activity_name, safe='')}/participants"

    # Act
    unregister_response = client.delete(unregister_url, params={"email": email})
    activities_response = client.get("/activities")

    # Assert
    assert unregister_response.status_code == 200
    assert unregister_response.json()["message"] == f"Removed {email} from {activity_name}"
    assert email not in activities_response.json()[activity_name]["participants"]


def test_unregister_participant_rejects_unknown_participant(client):
    # Arrange
    activity_name = "Chess Club"
    email = "missing.student@mergington.edu"
    unregister_url = f"/activities/{quote(activity_name, safe='')}/participants"

    # Act
    response = client.delete(unregister_url, params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found in this activity"


def test_unregister_participant_rejects_unknown_activity(client):
    # Arrange
    activity_name = "Unknown Club"
    email = "student@mergington.edu"
    unregister_url = f"/activities/{quote(activity_name, safe='')}/participants"

    # Act
    response = client.delete(unregister_url, params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"

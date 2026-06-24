def test_get_activities_returns_all_activities(client):
    # Arrange
    expected_activity = "Chess Club"
    required_keys = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get("/activities")
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert expected_activity in payload
    assert required_keys.issubset(payload[expected_activity].keys())


def test_get_activities_participants_are_a_list(client):
    # Arrange
    activity_name = "Programming Class"

    # Act
    response = client.get("/activities")
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert activity_name in payload
    assert isinstance(payload[activity_name]["participants"], list)

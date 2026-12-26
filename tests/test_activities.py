from src.app import activities


def test_get_activities_returns_all_activities_with_participants(client):
    # Arrange
    expected_names = set(activities)
    expected_chess_participants = list(activities["Chess Club"]["participants"])

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert set(body) == expected_names
    assert body["Chess Club"]["participants"] == expected_chess_participants

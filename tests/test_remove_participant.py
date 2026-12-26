from src.app import activities


def test_remove_participant_deletes_signed_up_student(client):
    # Arrange
    activity = "Programming Class"
    email = "emma@mergington.edu"  # already a participant in the initial data

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Removed {email} from {activity}"}
    assert email not in activities[activity]["participants"]


def test_remove_participant_normalizes_email(client):
    # Arrange
    activity = "Programming Class"
    email = "  EMMA@mergington.edu "

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert "emma@mergington.edu" not in activities[activity]["participants"]


def test_remove_participant_returns_404_for_unknown_activity(client):
    # Arrange
    activity = "Underwater Basket Weaving"
    email = "emma@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_remove_participant_returns_404_for_student_not_signed_up(client):
    # Arrange
    activity = "Gym Class"
    email = "nobody@mergington.edu"
    participants_before = list(activities[activity]["participants"])

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert activities[activity]["participants"] == participants_before

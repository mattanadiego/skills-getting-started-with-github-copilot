from src.app import activities


def test_signup_adds_student_to_activity(client):
    # Arrange
    activity = "Gym Class"
    email = "new-student@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity}"}
    assert email in activities[activity]["participants"]


def test_signup_returns_404_for_unknown_activity(client):
    # Arrange
    activity = "Underwater Basket Weaving"
    email = "new-student@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_rejects_email_already_signed_up(client):
    # Arrange
    activity = "Gym Class"
    email = "john@mergington.edu"  # already a participant in the initial data

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert activities[activity]["participants"].count(email) == 1


def test_signup_rejects_duplicate_with_different_casing_and_spaces(client):
    # Arrange
    activity = "Chess Club"
    client.post(f"/activities/{activity}/signup", params={"email": "Case-Test@mergington.edu"})

    # Act
    response = client.post(
        f"/activities/{activity}/signup", params={"email": "  case-test@MERGINGTON.edu "}
    )

    # Assert
    assert response.status_code == 400
    assert activities[activity]["participants"].count("case-test@mergington.edu") == 1

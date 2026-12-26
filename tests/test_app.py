from fastapi.testclient import TestClient

from src.app import activities, app

client = TestClient(app)


def test_signup_rejects_duplicate_email():
    activity = "Gym Class"
    email = "duplicate-test@mergington.edu"

    first = client.post(f"/activities/{activity}/signup", params={"email": email})
    second = client.post(f"/activities/{activity}/signup", params={"email": email})

    assert first.status_code == 200
    assert second.status_code == 400
    assert activities[activity]["participants"].count(email) == 1


def test_signup_rejects_duplicate_email_with_different_casing():
    activity = "Chess Club"

    client.post(f"/activities/{activity}/signup", params={"email": "Case-Test@mergington.edu"})
    response = client.post(
        f"/activities/{activity}/signup", params={"email": "  case-test@MERGINGTON.edu "}
    )

    assert response.status_code == 400
    assert activities[activity]["participants"].count("case-test@mergington.edu") == 1


def test_remove_participant_deletes_signed_up_student():
    activity = "Programming Class"
    email = "remove-test@mergington.edu"
    client.post(f"/activities/{activity}/signup", params={"email": email})

    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    assert response.status_code == 200
    assert email not in activities[activity]["participants"]


def test_remove_participant_rejects_student_not_signed_up():
    response = client.delete(
        "/activities/Gym Class/participants", params={"email": "nobody@mergington.edu"}
    )

    assert response.status_code == 404

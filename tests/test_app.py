from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


@pytest.fixture(autouse=True)
def restore_activities():
    original_activities = deepcopy(activities)
    yield
    activities.clear()
    activities.update(original_activities)


def test_get_activities_returns_available_activities():
    # Arrange
    expected_activities = deepcopy(activities)

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_activities


def test_signup_adds_student_to_activity():
    # Arrange
    email = "student@mergington.edu"

    # Act
    response = client.post(
        "/activities/チェス部/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"{email} さんを チェス部 に申し込みました"}
    assert email in activities["チェス部"]["participants"]


def test_signup_returns_not_found_for_unknown_activity():
    # Arrange
    activity_name = "存在しない活動"
    email = "student@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "活動が見つかりません"}


def test_signup_rejects_duplicate_registration():
    # Arrange
    email = activities["チェス部"]["participants"][0]

    # Act
    response = client.post(
        "/activities/チェス部/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {
        "detail": "この学生はすでにこの活動に申し込んでいます"
    }


def test_unregister_removes_student_from_activity():
    # Arrange
    activity_name = "サッカー部"
    email = "student@mergington.edu"
    activities[activity_name]["participants"].append(email)

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"{email} さんを {activity_name} から登録解除しました"
    }
    assert email not in activities[activity_name]["participants"]


def test_unregister_returns_not_found_for_unknown_activity():
    # Arrange
    activity_name = "存在しない活動"
    email = "student@mergington.edu"

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "活動が見つかりません"}


def test_unregister_rejects_unregistered_student():
    # Arrange
    activity_name = "サッカー部"
    email = "student@mergington.edu"

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "この学生はこの活動に登録されていません"}


import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_extra_get_post():
    response = requests.get(
        f"{BASE}/posts/1",
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_extra_create_post():
    data = {
        "title": "Extra API Test",
        "body": "Created for Lab 14",
        "userId": 1
    }

    response = requests.post(
        f"{BASE}/posts",
        json=data,
        timeout=10
    )

    assert response.status_code == 201

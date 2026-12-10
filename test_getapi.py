
import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"
MAX_SECONDS = 2.0


def test_get_posts():
    start = time.perf_counter()

    response = requests.get(
        BASE_URL + "/posts",
        timeout=10
    )

    secs = time.perf_counter() - start

    assert response.status_code == 200
    assert secs <= MAX_SECONDS

    data = response.json()
    assert len(data) > 0


def test_get_single_post():
    response = requests.get(
        BASE_URL + "/posts/1",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1


def test_get_invalid_post():
    response = requests.get(
        BASE_URL + "/posts/999999",
        timeout=10
    )

    assert response.status_code == 404

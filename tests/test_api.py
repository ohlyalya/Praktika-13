import os
import pytest
import requests

BASE_URL = os.getenv(
    "API_BASE_URL", "https://jsonplaceholder.typicode.com"
).rstrip("/")


def test_get_status():
    result = requests.get(BASE_URL + "/posts/1", timeout=10)
    print("API:", BASE_URL)
    print("GET /posts/1:", result.status_code)
    assert result.status_code == 200


def test_get_content():
    result = requests.get(BASE_URL + "/posts/1", timeout=10)
    post = result.json()
    print("Post ID:", post["id"])
    print("Title:", post.get("title"))
    assert post["id"] == 1
    assert "title" in post
    assert "body" in post


def test_post_creation():
    payload = {
        "title": "Test Post",
        "body": "Created by autotest",
        "userId": 1
    }
    result = requests.post(BASE_URL + "/posts", json=payload, timeout=10)
    print("POST /posts:", result.status_code)
    assert result.status_code == 201
    created = result.json()
    print("Created post:", created)
    assert created["title"] == payload["title"]
    assert "id" in created


@pytest.mark.parametrize("number, status", [(1, 200), (50, 200), (999, 404)])
def test_post_by_id(number, status):
    result = requests.get(f"{BASE_URL}/posts/{number}", timeout=10)
    print(f"Post {number}: expected {status}, received {result.status_code}")
    assert result.status_code == status

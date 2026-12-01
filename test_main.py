from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_and_get_card():
    # Создаем карточку
    response = client.post("/cards", json={"id": 1, "question": "2+2?", "answer": "4"})
    assert response.status_code == 200

    # Получаем её же
    response = client.get("/cards/1")
    assert response.status_code == 200
    assert response.json()["answer"] == "4"


def test_get_non_existent_card():
    response = client.get("/cards/999")
    assert response.status_code == 404


def test_duplicate_id():
    client.post("/cards", json={"id": 1, "question": "2+2?", "answer": "4"})
    response = client.post("/cards", json={"id": 1, "question": "3+3?", "answer": "6"})
    assert response.status_code == 400
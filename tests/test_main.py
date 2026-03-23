from fastapi.testclient import TestClient
from main import app, accounts, notes

client = TestClient(app)


def setup_function():
    accounts.clear()
    notes.clear()
    import main
    main.next_account_id = 1
    main.next_note_id = 1


def test_create_account():
    response = client.post("/accounts", json={"username": "rayan"})
    assert response.status_code == 200
    assert response.json()["username"] == "rayan"
    assert response.json()["id"] == 1


def test_duplicate_username():
    client.post("/accounts", json={"username": "rayan"})
    response = client.post("/accounts", json={"username": "rayan"})
    assert response.status_code == 409


def test_get_account():
    client.post("/accounts", json={"username": "rayan"})
    response = client.get("/accounts/1")
    assert response.status_code == 200
    assert response.json()["username"] == "rayan"


def test_add_and_get_notes():
    client.post("/accounts", json={"username": "rayan"})
    response = client.post(
        "/accounts/1/notes",
        json={
            "text": "my first note"})
    assert response.status_code == 200
    assert response.json()["text"] == "my first note"

    response = client.get("/accounts/1/notes")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["text"] == "my first note"

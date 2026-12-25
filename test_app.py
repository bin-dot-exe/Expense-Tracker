import pytest
from app import app, init_db


@pytest.fixture
def client(tmp_path):
    app.config["DB"] = str(tmp_path / "test.db")
    app.config["TESTING"] = True
    init_db()
    return app.test_client()


def test_home_empty(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"No expenses yet" in response.data


def test_add_expense(client):
    client.post("/add", data={"description": "Lunch", "amount": "55.50"})
    response = client.get("/")
    assert b"Lunch" in response.data
    assert b"55.50" in response.data


def test_invalid_amount_rejected(client):
    client.post("/add", data={"description": "Bad", "amount": "abc"})
    assert b"Bad" not in client.get("/").data


def test_negative_amount_rejected(client):
    client.post("/add", data={"description": "Refund", "amount": "-10"})
    assert b"Refund" not in client.get("/").data


def test_delete_expense(client):
    client.post("/add", data={"description": "Lunch", "amount": "55.50"})
    client.post("/delete/1")
    assert b"Lunch" not in client.get("/").data
import os
import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.routes import repository

# Setup TestClient
client = TestClient(app)

TEST_FILE = "test_expenses.json"

@pytest.fixture(autouse=True)
def setup_teardown():
    # Set the repository to use a test JSON file before each test
    repository.file_path = TEST_FILE
    repository.expenses = []
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    
    yield
    
    # Teardown after test
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)


def test_create_expense_success():
    payload = {
        "title": "Groceries",
        "amount": 45.5,
        "category": "Food",
        "date": "2024-10-15"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Groceries"
    assert data["amount"] == 45.5
    assert data["category"] == "Food"
    assert data["date"] == "2024-10-15"
    assert "id" in data


def test_create_expense_invalid_amount():
    payload = {
        "title": "Groceries",
        "amount": -10.0,
        "category": "Food",
        "date": "2024-10-15"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422


def test_create_expense_empty_title():
    payload = {
        "title": "",
        "amount": 45.5,
        "category": "Food",
        "date": "2024-10-15"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422


def test_list_expenses():
    client.post("/expenses", json={"title": "A", "amount": 10, "category": "Cat1", "date": "2024-10-01"})
    client.post("/expenses", json={"title": "B", "amount": 20, "category": "Cat2", "date": "2024-10-02"})
    
    response = client.get("/expenses")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    # Newest first means the 2024-10-02 one should be first
    assert data[0]["title"] == "B"
    assert data[1]["title"] == "A"


def test_filter_expenses_by_category():
    client.post("/expenses", json={"title": "A", "amount": 10, "category": "Food", "date": "2024-10-01"})
    client.post("/expenses", json={"title": "B", "amount": 20, "category": "Transport", "date": "2024-10-02"})
    
    response = client.get("/expenses?category=Food")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "Food"


def test_get_expense_success():
    create_resp = client.post("/expenses", json={"title": "A", "amount": 10, "category": "Food", "date": "2024-10-01"})
    expense_id = create_resp.json()["id"]
    
    response = client.get(f"/expenses/{expense_id}")
    assert response.status_code == 200
    assert response.json()["id"] == expense_id


def test_get_expense_not_found():
    response = client.get("/expenses/invalid-uuid")
    assert response.status_code == 404


def test_delete_expense_success():
    create_resp = client.post("/expenses", json={"title": "A", "amount": 10, "category": "Food", "date": "2024-10-01"})
    expense_id = create_resp.json()["id"]
    
    delete_resp = client.delete(f"/expenses/{expense_id}")
    assert delete_resp.status_code == 204
    
    get_resp = client.get(f"/expenses/{expense_id}")
    assert get_resp.status_code == 404


def test_delete_expense_not_found():
    response = client.delete("/expenses/invalid-uuid")
    assert response.status_code == 404


def test_get_total():
    client.post("/expenses", json={"title": "A", "amount": 10.5, "category": "Food", "date": "2024-10-01"})
    client.post("/expenses", json={"title": "B", "amount": 20.0, "category": "Transport", "date": "2024-10-02"})
    
    response = client.get("/expenses/total")
    assert response.status_code == 200
    assert response.json() == 30.5


def test_get_total_by_category():
    client.post("/expenses", json={"title": "A", "amount": 10.5, "category": "Food", "date": "2024-10-01"})
    client.post("/expenses", json={"title": "B", "amount": 20.0, "category": "Transport", "date": "2024-10-02"})
    
    response = client.get("/expenses/total?category=Food")
    assert response.status_code == 200
    assert response.json() == 10.5


def test_get_total_empty():
    response = client.get("/expenses/total")
    assert response.status_code == 200
    assert response.json() == 0.0


def test_get_summary():
    client.post("/expenses", json={"title": "A", "amount": 10.5, "category": "Food", "date": "2024-10-01"})
    client.post("/expenses", json={"title": "B", "amount": 20.0, "category": "Transport", "date": "2024-10-02"})
    client.post("/expenses", json={"title": "C", "amount": 5.0, "category": "Food", "date": "2024-10-03"})
    
    response = client.get("/expenses/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["Food"] == 15.5
    assert data["Transport"] == 20.0


def test_get_summary_empty():
    response = client.get("/expenses/summary")
    assert response.status_code == 200
    assert response.json() == {}


def test_update_expense_success():
    create_resp = client.post("/expenses", json={"title": "A", "amount": 10, "category": "Food", "date": "2024-10-01"})
    expense_id = create_resp.json()["id"]
    
    update_payload = {"title": "Updated A", "amount": 15.0}
    update_resp = client.put(f"/expenses/{expense_id}", json=update_payload)
    assert update_resp.status_code == 200
    data = update_resp.json()
    assert data["title"] == "Updated A"
    assert data["amount"] == 15.0
    assert data["category"] == "Food" # Should remain unchanged
    assert data["date"] == "2024-10-01"


def test_update_expense_not_found():
    response = client.put("/expenses/invalid-uuid", json={"title": "Doesn't matter"})
    assert response.status_code == 404

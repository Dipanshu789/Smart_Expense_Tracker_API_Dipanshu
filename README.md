# Smart Expense Tracker API

A production-ready REST API for managing personal expenses, built with FastAPI. It features robust input validation using Pydantic v2 and persists data in a local JSON file across restarts using a separated repository pattern. FastAPI was chosen for its excellent async support, strict data typing, and out-of-the-box OpenAPI documentation. The in-memory repository with JSON serialization guarantees separation of concerns, keeping the routing layer clean and allowing the storage strategy to be swapped out easily in the future.

## Installation

```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On Linux/macOS
# source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Server

To start the API server:
```bash
uvicorn src.main:app --reload
```
The server will be available at `http://localhost:8000`.

## Running the Tests

To run the automated test suite, ensure your virtual environment is activated, then run:
```bash
pytest
```

## Endpoints

- **Create Expense**: `POST /expenses`
  ```bash
  curl -X POST http://localhost:8000/expenses -H "Content-Type: application/json" -d '{"title": "Groceries", "amount": 45.50, "category": "Food", "date": "2024-10-15"}'
  ```
- **List Expenses**: `GET /expenses` (or filter: `GET /expenses?category=Food`)
  ```bash
  curl http://localhost:8000/expenses
  ```
- **Get Expense**: `GET /expenses/{id}`
  ```bash
  curl http://localhost:8000/expenses/some-uuid-here
  ```
- **Delete Expense**: `DELETE /expenses/{id}`
  ```bash
  curl -X DELETE http://localhost:8000/expenses/some-uuid-here
  ```
- **Total Expenses**: `GET /expenses/total`
  ```bash
  curl http://localhost:8000/expenses/total
  ```
- **Total by Category**: `GET /expenses/total?category=Food`
  ```bash
  curl "http://localhost:8000/expenses/total?category=Food"
  ```
- **Summary by Category**: `GET /expenses/summary`
  ```bash
  curl http://localhost:8000/expenses/summary
  ```

## Bonus Feature: Enhanced OpenAPI Documentation

This project implements **OpenAPI/Swagger docs** as its primary bonus feature. The auto-generated documentation is available at `/docs` when running the server (e.g., `http://localhost:8000/docs`). 

It goes beyond the standard FastAPI defaults by utilizing Pydantic `Field` and router schema configurations to provide rich parameter descriptions, meaningful examples for inputs, and explicit response models. This ensures the documentation is genuinely useful for consumers.

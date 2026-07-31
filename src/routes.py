from typing import Dict, List, Optional

from fastapi import APIRouter, HTTPException, Query, status, Path

from .models import ExpenseCreate, ExpenseOut, ExpenseUpdate
from .repository import ExpenseRepository

router = APIRouter(prefix="/expenses", tags=["Expenses"])

# Use a singleton repository instance for the routes
repository = ExpenseRepository()


@router.post(
    "",
    response_model=ExpenseOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new expense",
    description="Creates a new expense with a server-generated UUID. Validates that the amount is positive and title/category are not empty."
)
def create_expense(expense: ExpenseCreate):
    return repository.create(expense)


@router.get(
    "",
    response_model=List[ExpenseOut],
    summary="List all expenses",
    description="Returns a list of all expenses, sorted newest first. Can be optionally filtered by category."
)
def list_expenses(category: Optional[str] = Query(None, description="Optional category to filter by. **Tip:** Try 'Food' or 'Transport'.")):
    return repository.get_all(category=category)


@router.get(
    "/total",
    response_model=float,
    summary="Get total expenses",
    description="Calculates the total amount of all expenses. Can be optionally filtered by category."
)
def get_total(category: Optional[str] = Query(None, description="Optional category to filter by. **Tip:** Try 'Food' or 'Transport'.")):
    return repository.get_total(category=category)


@router.get(
    "/summary",
    response_model=Dict[str, float],
    summary="Get expense summary by category",
    description="Returns a dictionary mapping each category to its total expense amount."
)
def get_summary():
    return repository.get_summary()


@router.get(
    "/{expense_id}",
    response_model=ExpenseOut,
    summary="Get a specific expense",
    description="Retrieves a single expense by its UUID."
)
def get_expense(
    expense_id: str = Path(..., description="The unique UUID of the expense. **Tip:** Copy an ID from the list expenses response.")
):
    expense = repository.get_by_id(expense_id)
    if not expense:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    return expense


@router.delete(
    "/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an expense",
    description="Deletes an expense by its UUID."
)
def delete_expense(
    expense_id: str = Path(..., description="The unique UUID of the expense. **Tip:** Copy an ID from the list expenses response.")
):
    deleted = repository.delete(expense_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    return None


@router.put(
    "/{expense_id}",
    response_model=ExpenseOut,
    summary="Update an expense",
    description="Updates an existing expense by its UUID."
)
def update_expense(
    expense_in: ExpenseUpdate,
    expense_id: str = Path(..., description="The unique UUID of the expense. **Tip:** Copy an ID from the list expenses response.")
):
    expense = repository.update(expense_id, expense_in)
    if not expense:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    return expense

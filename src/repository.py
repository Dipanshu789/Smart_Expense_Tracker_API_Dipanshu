import json
import os
import uuid
from typing import Dict, List, Optional
import datetime

from .models import ExpenseCreate, ExpenseOut, ExpenseUpdate


class ExpenseRepository:
    """
    In-memory storage for expenses with JSON file persistence.
    """
    def __init__(self, file_path: str = "expenses.json"):
        self.file_path = file_path
        self.expenses: List[Dict] = []
        self._load()

    def _load(self) -> None:
        """Loads expenses from the JSON file if it exists."""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, "r", encoding="utf-8") as f:
                    self.expenses = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.expenses = []
        else:
            self.expenses = []

    def _save(self) -> None:
        """Saves current expenses to the JSON file."""
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=2)

    def create(self, expense_in: ExpenseCreate) -> ExpenseOut:
        """Creates a new expense, saves it, and returns the output model."""
        new_expense_dict = expense_in.model_dump()
        # Convert date to string for JSON serialization
        new_expense_dict["date"] = new_expense_dict["date"].isoformat()
        
        # Generate ID
        new_id = str(uuid.uuid4())
        
        expense_data = {"id": new_id, **new_expense_dict}
        self.expenses.append(expense_data)
        self._save()
        
        return ExpenseOut(**expense_data)

    def get_all(self, category: Optional[str] = None) -> List[ExpenseOut]:
        """Returns all expenses, optionally filtered by category. Newest first."""
        filtered = self.expenses
        if category:
            filtered = [e for e in self.expenses if e["category"].lower() == category.lower()]
            
        # Sort by date descending to have newest first
        sorted_expenses = sorted(filtered, key=lambda x: x["date"], reverse=True)
        return [ExpenseOut(**e) for e in sorted_expenses]

    def get_by_id(self, expense_id: str) -> Optional[ExpenseOut]:
        """Retrieves an expense by ID, or None if not found."""
        for e in self.expenses:
            if e["id"] == expense_id:
                return ExpenseOut(**e)
        return None

    def update(self, expense_id: str, expense_in: ExpenseUpdate) -> Optional[ExpenseOut]:
        """Updates an expense by ID."""
        for i, e in enumerate(self.expenses):
            if e["id"] == expense_id:
                update_data = expense_in.model_dump(exclude_unset=True)
                if "date" in update_data and isinstance(update_data["date"], datetime.date):
                     update_data["date"] = update_data["date"].isoformat()
                
                updated_expense = {**e, **update_data}
                self.expenses[i] = updated_expense
                self._save()
                return ExpenseOut(**updated_expense)
        return None

    def delete(self, expense_id: str) -> bool:
        """Deletes an expense by ID. Returns True if deleted, False if not found."""
        for i, e in enumerate(self.expenses):
            if e["id"] == expense_id:
                del self.expenses[i]
                self._save()
                return True
        return False

    def get_total(self, category: Optional[str] = None) -> float:
        """Calculates total expenses, optionally filtered by category."""
        filtered = self.expenses
        if category:
            filtered = [e for e in self.expenses if e["category"].lower() == category.lower()]
        return sum(e["amount"] for e in filtered)

    def get_summary(self) -> Dict[str, float]:
        """Returns a summary of totals broken down by category."""
        summary = {}
        for e in self.expenses:
            cat = e["category"]
            summary[cat] = summary.get(cat, 0.0) + e["amount"]
        return summary

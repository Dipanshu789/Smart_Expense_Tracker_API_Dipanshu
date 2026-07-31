import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    """Schema for creating a new expense."""
    title: str = Field(
        ...,
        min_length=1,
        description="The title or description of the expense. Cannot be empty. **Tip:** Be descriptive, e.g., 'Weekly Groceries' or 'Uber to Airport'.",
        examples=["Groceries"]
    )
    amount: float = Field(
        ...,
        gt=0,
        description="The amount of the expense. Must be greater than 0. **Tip:** Use a positive number with up to two decimal places, e.g., 45.50.",
        examples=[45.50]
    )
    category: str = Field(
        ...,
        min_length=1,
        description="The category of the expense. Cannot be empty. **Tip:** Use broad categories like 'Food', 'Transport', or 'Utilities' for better summaries.",
        examples=["Food"]
    )
    date: datetime.date = Field(
        ...,
        description="The date of the expense in ISO format (YYYY-MM-DD). **Tip:** Ensure the format is strictly YYYY-MM-DD, e.g., 2024-10-15.",
        examples=["2024-10-15"]
    )


class ExpenseUpdate(BaseModel):
    """Schema for updating an existing expense."""
    title: Optional[str] = Field(
        None,
        min_length=1,
        description="The title or description of the expense. **Tip:** Be descriptive, e.g., 'Weekly Groceries'.",
        examples=["Groceries"]
    )
    amount: Optional[float] = Field(
        None,
        gt=0,
        description="The amount of the expense. Must be greater than 0. **Tip:** Use a positive number, e.g., 45.50.",
        examples=[45.50]
    )
    category: Optional[str] = Field(
        None,
        min_length=1,
        description="The category of the expense. **Tip:** Use broad categories like 'Food' or 'Transport'.",
        examples=["Food"]
    )
    date: Optional[datetime.date] = Field(
        None,
        description="The date of the expense in ISO format. **Tip:** e.g., 2024-10-15.",
        examples=["2024-10-15"]
    )


class ExpenseOut(ExpenseCreate):
    """Schema for returning an expense."""
    id: str = Field(
        ...,
        description="The unique server-generated UUID of the expense.",
        examples=["123e4567-e89b-12d3-a456-426614174000"]
    )

from typing import TypedDict


class ExpenseData(TypedDict):
    description: str
    category: str
    amount: str
    date: str


# the dates are inside the trip from VALID_TRIP_CREATION_DATA
API_EXPENSE_DATA = {
    "description": "Expense from API",
    "category": "Food",
    "amount": 50,
    "currency": "USD",
    "date": "2027-06-10",
}

UI_EXPENSE_DATA: ExpenseData = {
    "description": "Hotel stay",
    "category": "Accommodation",
    "amount": "100",
    "date": "2027-06-11",
}

UPDATED_EXPENSE_DATA: ExpenseData = {
    "description": "Train tickets",
    "category": "Transportation",
    "amount": "40",
    "date": "2027-06-12",
}

NEW_BUDGET = "1000"
CANCELLED_BUDGET = "5"

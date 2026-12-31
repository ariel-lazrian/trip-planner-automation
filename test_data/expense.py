from typing import TypedDict

from messages import BudgetErrorKey, ExpenseErrorKey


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

API_BUDGET_DATA = {
    "budget": 1000,
    "currency": "USD",
}

UI_EXPENSE_DATA: ExpenseData = {
    "description": "Hotel stay",
    "category": "Accommodation",
    "amount": "100",
    "date": "2027-06-11",
}

UI_EXPENSE_CASES: list[ExpenseData] = [
    UI_EXPENSE_DATA,
    {
        **UI_EXPENSE_DATA,
        "description": "A",
    },
]

# always 500 more than the budget from API_BUDGET_DATA
OVER_BUDGET_EXPENSE_DATA: ExpenseData = {
    **UI_EXPENSE_DATA,
    "amount": str(API_BUDGET_DATA["budget"] + 500),
}

UI_EURO_EXPENSE_DATA: ExpenseData = {
    "description": "Dinner in Lisbon",
    "category": "Food",
    "amount": "25",
    "date": "2027-06-12",
}

# the currency is chosen in the budget form, not in the expense form
EURO_BUDGET_DATA = {
    "amount": "1000",
    "currency": "EUR",
}

# how the app shows each currency next to an amount
CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "€",
}

# each case makes one field of the valid data invalid.
# "date_from_trip" is (trip field, days to add): the test sets the date from its own trip
NEGATIVE_EXPENSE_CASES: list[dict] = [
    {
        "error_message_key": ExpenseErrorKey.DESCRIPTION_REQUIRED,
        "expense_data": {**UI_EXPENSE_DATA, "description": ""},
    },
    {
        "error_message_key": ExpenseErrorKey.AMOUNT_REQUIRED,
        "expense_data": {**UI_EXPENSE_DATA, "amount": ""},
    },
    {
        "error_message_key": ExpenseErrorKey.AMOUNT_GREATER_THAN_ZERO,
        "expense_data": {**UI_EXPENSE_DATA, "amount": "-1"},
    },
    {
        "error_message_key": ExpenseErrorKey.DATE_REQUIRED,
        "expense_data": {**UI_EXPENSE_DATA, "date": ""},
    },
    {
        "error_message_key": ExpenseErrorKey.EXPENSE_DATE_BEFORE_TRIP_START,
        # one day before the trip starts, it works the same as the other  data, only that it moves to the next line
        "expense_data": UI_EXPENSE_DATA,
        "date_from_trip": ("start_date", -1),
    },
    {
        "error_message_key": ExpenseErrorKey.EXPENSE_DATE_AFTER_TRIP_END,
        # one day after the trip ends
        "expense_data": UI_EXPENSE_DATA,
        "date_from_trip": ("end_date", 1),
    },
]

UPDATED_EXPENSE_DATA: ExpenseData = {
    "description": "Train tickets",
    "category": "Transportation",
    "amount": "40",
    "date": "2027-06-12",
}

BUDGET_DATA = {
    "new_amount": "1000",
    "cancelled_amount": "5",
}

BUDGET_AFTER_EXPENSE_DATA = {
    "amount": "2000",
    "displayed_amount": "2,000",
    "currency": "EUR",
}

BUDGET_EDIT_CASES = [
    {
        "amount": "1000",
        "displayed_amount": "1,000",
    },
    {
        "amount": "12345678901",
        "displayed_amount": "12,345,678,901",
    },
]

BUDGET_VALIDATION_CASES = [
    {
        "error_message_key": BudgetErrorKey.AMOUNT_REQUIRED,
        "budget_data": {"amount": ""},
    },
    {
        "error_message_key": BudgetErrorKey.AMOUNT_NEGATIVE,
        "budget_data": {"amount": "-1"},
    },
]

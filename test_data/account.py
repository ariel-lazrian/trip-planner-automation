from typing import TypedDict
from uuid import uuid4

from messages import (
    LOGIN_ERROR_MESSAGES,
    CreateAccountErrorKey,
    LoginErrorKey,
)


class AccountData(TypedDict):
    full_name: str
    email: str
    password: str
    confirm_password: str


# The email is unique per run, because the app rejects a registered address.
NEW_ACCOUNT_DATA: AccountData = {
    "full_name": "Test User",
    "email": f"user-{uuid4().hex}@example.com",
    "password": "Password123!",
    "confirm_password": "Password123!",
}

NEGATIVE_ACCOUNT_CASES: list[dict] = [
    {
        "error_message_key": CreateAccountErrorKey.FULL_NAME_REQUIRED,
        "account_data": {**NEW_ACCOUNT_DATA, "full_name": ""},
    },
    {
        "error_message_key": CreateAccountErrorKey.EMAIL_REQUIRED,
        "account_data": {**NEW_ACCOUNT_DATA, "email": ""},
    },
    {
        "error_message_key": CreateAccountErrorKey.INVALID_EMAIL,
        "account_data": {**NEW_ACCOUNT_DATA, "email": "123456789"},
    },
    {
        "error_message_key": CreateAccountErrorKey.PASSWORD_REQUIRED,
        "account_data": {**NEW_ACCOUNT_DATA, "password": ""},
    },
    {
        "error_message_key": CreateAccountErrorKey.CONFIRM_PASSWORD_REQUIRED,
        "account_data": {**NEW_ACCOUNT_DATA, "confirm_password": ""},
    },
    {
        "error_message_key": CreateAccountErrorKey.PASSWORD_TOO_SHORT,
        "account_data": {
            **NEW_ACCOUNT_DATA,
            "password": "short",
            "confirm_password": "short",
        },
    },
    {
        "error_message_key": CreateAccountErrorKey.PASSWORDS_DO_NOT_MATCH,
        "account_data": {
            **NEW_ACCOUNT_DATA,
            "confirm_password": "DifferentPassword123!",
        },
    },
]

NEGATIVE_LOGIN_CASES: list[dict] = [
    {
        "email": "",
        "password": "Password123!",
        "error_message": LOGIN_ERROR_MESSAGES[LoginErrorKey.EMAIL_REQUIRED],
    },
    {
        "email": "user@example.com",
        "password": "",
        "error_message": LOGIN_ERROR_MESSAGES[LoginErrorKey.PASSWORD_REQUIRED],
    },
    {
        "email": "missing-user@example.com",
        "password": "WrongPassword123!",
        "error_message": LOGIN_ERROR_MESSAGES[LoginErrorKey.SESSION_EXPIRED],
    },
]

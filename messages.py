"""Centralized user-facing text from the Trip Planner application."""

from enum import StrEnum

# each key is defined once in its enum; the dict maps it to the app's text
#ask about if every key and message should be and
#  ask about the place for every button or image or anything ui if it should have different file 

class DataSuccessKey(StrEnum):
    DATA_RESET = "data_reset"


DATA_SUCCESS_MESSAGES = {
    DataSuccessKey.DATA_RESET: "Data reset successfully",
}


class TripSuccessKey(StrEnum):
    TRIP_CREATED = "trip_created"
    TRIP_UPDATED = "trip_updated"
    TRIP_DELETED = "trip_deleted"
    DAY_ADDED = "day_added"
    DAY_UPDATED = "day_updated"
    DAY_DELETED = "day_deleted"
    ACTIVITY_ADDED = "activity_added"
    ACTIVITY_UPDATED = "activity_updated"
    ACTIVITY_DELETED = "activity_deleted"
    JOURNAL_ADDED = "journal_added"
    JOURNAL_UPDATED = "journal_updated"
    JOURNAL_DELETED = "journal_deleted"


TRIP_SUCCESS_MESSAGES = {
    TripSuccessKey.TRIP_CREATED: "Trip created successfully",
    TripSuccessKey.TRIP_UPDATED: "Trip updated successfully",
    TripSuccessKey.TRIP_DELETED: "Trip deleted successfully",
    TripSuccessKey.DAY_ADDED: "Day added successfully",
    TripSuccessKey.DAY_UPDATED: "Day updated successfully",
    TripSuccessKey.DAY_DELETED: "Day deleted successfully",
    TripSuccessKey.ACTIVITY_ADDED: "Activity added successfully",
    TripSuccessKey.ACTIVITY_UPDATED: "Activity updated successfully",
    TripSuccessKey.ACTIVITY_DELETED: "Activity deleted successfully",
    TripSuccessKey.JOURNAL_ADDED: "Journal entry added successfully",
    TripSuccessKey.JOURNAL_UPDATED: "Journal entry updated successfully",
    TripSuccessKey.JOURNAL_DELETED: "Journal entry deleted successfully",
}


class BudgetSuccessKey(StrEnum):
    BUDGET_UPDATED = "budget_updated"
    EXPENSE_ADDED = "expense_added"
    EXPENSE_UPDATED = "expense_updated"
    EXPENSE_DELETED = "expense_deleted"


BUDGET_SUCCESS_MESSAGES = {
    BudgetSuccessKey.BUDGET_UPDATED: "Budget updated successfully",
    BudgetSuccessKey.EXPENSE_ADDED: "Expense added successfully",
    BudgetSuccessKey.EXPENSE_UPDATED: "Expense updated successfully",
    BudgetSuccessKey.EXPENSE_DELETED: "Expense deleted successfully",
}


class ExpenseErrorKey(StrEnum):
    DESCRIPTION_REQUIRED = "description_required"
    AMOUNT_REQUIRED = "amount_required"
    AMOUNT_GREATER_THAN_ZERO = "amount_greater_than_zero"
    DATE_REQUIRED = "date_required"
    EXPENSE_DATE_BEFORE_TRIP_START = "expense_date_before_trip_start"
    EXPENSE_DATE_AFTER_TRIP_END = "expense_date_after_trip_end"


EXPENSE_ERROR_MESSAGES = {
    ExpenseErrorKey.DESCRIPTION_REQUIRED: "Description is required",
    ExpenseErrorKey.AMOUNT_REQUIRED: "Amount is required",
    ExpenseErrorKey.AMOUNT_GREATER_THAN_ZERO: "Amount must be greater than 0",
    ExpenseErrorKey.DATE_REQUIRED: "Date is required",
    ExpenseErrorKey.EXPENSE_DATE_BEFORE_TRIP_START: "Expense date must be on or after trip start ({trip_start})",
    ExpenseErrorKey.EXPENSE_DATE_AFTER_TRIP_END: "Expense date must be on or before trip end ({trip_end})",
}


class JournalErrorKey(StrEnum):
    TITLE_REQUIRED = "title_required"
    DATE_REQUIRED = "date_required"
    CONTENT_REQUIRED = "content_required"
    DATE_BEFORE_TRIP_START = "date_before_trip_start"
    DATE_AFTER_TRIP_END = "date_after_trip_end"


JOURNAL_ERROR_MESSAGES = {
    JournalErrorKey.TITLE_REQUIRED: "Title is required",
    JournalErrorKey.DATE_REQUIRED: "Date is required",
    JournalErrorKey.CONTENT_REQUIRED: "Content is required",
    JournalErrorKey.DATE_BEFORE_TRIP_START: "Journal entry date must be on or after trip start ({trip_start})",
    JournalErrorKey.DATE_AFTER_TRIP_END: "Journal entry date must be on or before trip end ({trip_end})",
}


class BudgetErrorKey(StrEnum):
    AMOUNT_REQUIRED = "budget_amount_required"
    AMOUNT_NEGATIVE = "budget_amount_negative"


BUDGET_ERROR_MESSAGES = {
    BudgetErrorKey.AMOUNT_REQUIRED: "Budget Amount is required",
    BudgetErrorKey.AMOUNT_NEGATIVE: "Budget must be a number >= 0",
}


class CommonErrorKey(StrEnum):
    SAVE_FAILED = "save_failed"


COMMON_ERROR_MESSAGES = {
    CommonErrorKey.SAVE_FAILED: "Unable to save your changes. Please try again",
}


class TripErrorKey(StrEnum):
    TRIP_NAME_REQUIRED = "trip_name_required"
    DESTINATION_REQUIRED = "destination_required"
    START_DATE_REQUIRED = "start_date_required"
    END_DATE_REQUIRED = "end_date_required"
    START_DATE_AFTER_END_DATE = "start_date_after_end_date"
    START_DATE_IN_PAST = "start_date_in_past"
    END_DATE_TOO_FAR_IN_FUTURE = "end_date_too_far_in_future"
    TRIP_NOT_FOUND = "trip_not_found"


TRIP_ERROR_MESSAGES = {
    TripErrorKey.TRIP_NAME_REQUIRED: "Trip name is required",
    TripErrorKey.DESTINATION_REQUIRED: "Destination is required",
    TripErrorKey.START_DATE_REQUIRED: "Start date is required",
    TripErrorKey.END_DATE_REQUIRED: "End date is required",
    TripErrorKey.START_DATE_AFTER_END_DATE: "End date cannot be earlier than start date",
    TripErrorKey.START_DATE_IN_PAST: "Start date cannot be in the past",
    TripErrorKey.END_DATE_TOO_FAR_IN_FUTURE: "End date cannot be more than 90 years in the future",
    TripErrorKey.TRIP_NOT_FOUND: "Trip not found",
}


class LoginErrorKey(StrEnum):
    SESSION_EXPIRED = "session_expired"
    EMAIL_REQUIRED = "email_required"
    PASSWORD_REQUIRED = "password_required"


LOGIN_ERROR_MESSAGES = {
    LoginErrorKey.SESSION_EXPIRED: "Wrong Password or Email",
    LoginErrorKey.EMAIL_REQUIRED: "Email is required",
    LoginErrorKey.PASSWORD_REQUIRED: "Password is required",
}


class CreateAccountErrorKey(StrEnum):
    FULL_NAME_REQUIRED = "full_name_required"
    EMAIL_REQUIRED = "email_required"
    INVALID_EMAIL = "invalid_email"
    PASSWORD_REQUIRED = "password_required"
    CONFIRM_PASSWORD_REQUIRED = "confirm_password_required"
    PASSWORD_TOO_SHORT = "password_too_short"
    PASSWORDS_DO_NOT_MATCH = "passwords_do_not_match"


CREATE_ACCOUNT_ERROR_MESSAGES = {
    CreateAccountErrorKey.FULL_NAME_REQUIRED: "Full name is required",
    CreateAccountErrorKey.EMAIL_REQUIRED: "Email is required",
    CreateAccountErrorKey.INVALID_EMAIL: "An email address must have an @-sign.",
    CreateAccountErrorKey.PASSWORD_REQUIRED: "Password is required",
    CreateAccountErrorKey.CONFIRM_PASSWORD_REQUIRED: "Please confirm your password",
    CreateAccountErrorKey.PASSWORD_TOO_SHORT: "Password must be at least 6 characters",
    CreateAccountErrorKey.PASSWORDS_DO_NOT_MATCH: "Passwords do not match",
}


class ConfirmationKey(StrEnum):
    DELETE_ACTIVITY = "delete_activity"
    DELETE_DAY = "delete_day"
    DELETE_TRIP = "delete_trip"
    RESET_DATA = "reset_data"


CONFIRMATION_MESSAGES = {
    ConfirmationKey.DELETE_ACTIVITY: "Are you sure you want to delete this activity? This cannot be undone.",
    ConfirmationKey.DELETE_DAY: "Are you sure you want to delete this day and all its activities? This cannot be undone.",
    ConfirmationKey.DELETE_TRIP: "Are you sure you want to delete this trip? This action cannot be undone.",
    ConfirmationKey.RESET_DATA: "This will delete all trips and restore the default sample data. Are you sure?",
}

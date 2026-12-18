"""Centralized user-facing text from the Trip Planner application."""

from enum import StrEnum

# each key is defined once in its enum; the dict maps it to the app's text


class SuccessKey(StrEnum):
    TRIP_CREATED = "trip_created"
    TRIP_UPDATED = "trip_updated"
    TRIP_DELETED = "trip_deleted"
    DATA_RESET = "data_reset"
    DAY_ADDED = "day_added"
    DAY_UPDATED = "day_updated"
    DAY_DELETED = "day_deleted"
    ACTIVITY_ADDED = "activity_added"
    ACTIVITY_UPDATED = "activity_updated"
    ACTIVITY_DELETED = "activity_deleted"


SUCCESS_MESSAGES = {
    SuccessKey.TRIP_CREATED: "Trip created successfully",
    SuccessKey.TRIP_UPDATED: "Trip updated successfully",
    SuccessKey.TRIP_DELETED: "Trip deleted successfully",
    SuccessKey.DATA_RESET: "Data reset successfully",
    SuccessKey.DAY_ADDED: "Day added successfully",
    SuccessKey.DAY_UPDATED: "Day updated successfully",
    SuccessKey.DAY_DELETED: "Day deleted successfully",
    SuccessKey.ACTIVITY_ADDED: "Activity added successfully",
    SuccessKey.ACTIVITY_UPDATED: "Activity updated successfully",
    SuccessKey.ACTIVITY_DELETED: "Activity deleted successfully",
}


class ErrorKey(StrEnum):
    REQUIRED_FIELD = "required_field"
    DATA_FIELD = "data_field"
    TRIP_NAME_REQUIRED = "trip_name_required"
    DESTINATION_REQUIRED = "destination_required"
    START_DATE_REQUIRED = "start_date_required"
    END_DATE_REQUIRED = "end_date_required"
    START_DATE_AFTER_END_DATE = "start_date_after_end_date"
    START_DATE_IN_PAST = "start_date_in_past"
    END_DATE_TOO_FAR_IN_FUTURE = "end_date_too_far_in_future"
    TRIP_NOT_FOUND = "trip_not_found"
    SAVE_FAILED = "save_failed"


ERROR_MESSAGES = {
    ErrorKey.REQUIRED_FIELD: "This field is required",
    ErrorKey.DATA_FIELD: "Data is required",
    ErrorKey.TRIP_NAME_REQUIRED: "Trip name is required",
    ErrorKey.DESTINATION_REQUIRED: "Destination is required",
    ErrorKey.START_DATE_REQUIRED: "Start date is required",
    ErrorKey.END_DATE_REQUIRED: "End date is required",
    ErrorKey.START_DATE_AFTER_END_DATE: "End date cannot be earlier than start date",
    ErrorKey.START_DATE_IN_PAST: "Start date cannot be in the past",
    ErrorKey.END_DATE_TOO_FAR_IN_FUTURE: "End date cannot be more than 90 years in the future",
    ErrorKey.TRIP_NOT_FOUND: "Trip not found",
    ErrorKey.SAVE_FAILED: "Unable to save your changes. Please try again",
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

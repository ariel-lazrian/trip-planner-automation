from datetime import date, datetime, timedelta
from collections.abc import Mapping


def shift_date(iso_date: str, days: int) -> str:
    """('2027-06-10', -1) -> '2027-06-09'"""
    return (date.fromisoformat(iso_date) + timedelta(days=days)).isoformat()


def format_date(iso_date: str) -> str:
    """'2027-06-15' -> 'Jun 15, 2027' (the date text shown on cards)."""
    d = date.fromisoformat(iso_date)
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def format_trip_error(
    error_key: str,
    trip: dict,
    error_messages: Mapping[str, str],
) -> str:
    return error_messages[error_key].format(
        trip_start=format_date(trip["start_date"]),
        trip_end=format_date(trip["end_date"]),
    )


def form_data_for_trip(case: dict, trip: dict, data_key: str) -> dict:
    """Return case form data, adjusting its date from the trip when requested."""
    if "date_from_trip" not in case:
        return case[data_key]
    field, days = case["date_from_trip"]
    # case = {
    #     "error_message_key": ...,                       # the error we expect to see
    #     "expense_data": {"description": ..., ...},      # what to type into the form
    #     "date_from_trip": ("start_date", -1),           # only in the two date cases
    # }
    # so case["expense_data"] = "expensa_data" is the key and case asks for it
    return {**case[data_key], "date": shift_date(trip[field], days)}


def format_date_range(start_date: str, end_date: str) -> str:
    return f"{format_date(start_date)} — {format_date(end_date)}"


def format_calendar_month(iso_date: str) -> str:
    """'2027-06-10' -> 'June 2027' (the calendar header text)."""
    # convert the iso_date string to a date object using date.fromisoformat, then format it to "Month Year" format using strftime
    return date.fromisoformat(iso_date).strftime("%B %Y")


# convert the iso_date string to a date object using date.fromisoformat,
# then format it to "Month Day, Year" format using strftime
def format_calendar_day(iso_date: str) -> str:
    """'2027-06-10' -> 'June 10, 2027' (the calendar day button name)."""
    d = date.fromisoformat(iso_date)
    # June 15, 2027
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def months_between(month_label: str, iso_date: str) -> int:
    """Months from a 'June 2027' label to iso_date's month (negative = backwards)."""
    # June 2027
    shown = datetime.strptime(month_label, "%B %Y")
    # it is converted from a string in the format 'YYYY-MM-DD' to a date object using date.fromisoformat
    target = date.fromisoformat(iso_date)
    # target and shows are date object so i can get to year and month attributes,
    return (target.year - shown.year) * 12 + (target.month - shown.month)


def calculate_trip_duration(start_date: str, end_date: str) -> int:
    # formisoformat, it is used to convert a string in the format 'YYYY-MM-DD' to a date object
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)
    return (end - start).days + 1

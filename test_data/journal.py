from typing import TypedDict

from messages import JournalErrorKey


class JournalData(TypedDict):
    title: str
    date: str
    content: str


UI_JOURNAL_DATA: JournalData = {
    "title": "Lisbon sunset",
    "date": "2027-06-11",
    "content": "Watched the sunset over the river.",
}

UI_JOURNAL_CASES: list[JournalData] = [
    UI_JOURNAL_DATA,
    {**UI_JOURNAL_DATA, "title": "J" * 100},
    {**UI_JOURNAL_DATA, "content": "C" * 150},
]

UPDATED_JOURNAL_DATA: JournalData = {
    "title": "Lisbon waterfront",
    "date": "2027-06-12",
    "content": "Walked along the waterfront and explored the old town.",
}

NEGATIVE_JOURNAL_CASES: list[dict] = [
    {
        "error_message_key": JournalErrorKey.TITLE_REQUIRED,
        "journal_data": {**UI_JOURNAL_DATA, "title": ""},
    },
    {
        "error_message_key": JournalErrorKey.DATE_REQUIRED,
        "journal_data": {**UI_JOURNAL_DATA, "date": ""},
    },
    {
        "error_message_key": JournalErrorKey.CONTENT_REQUIRED,
        "journal_data": {**UI_JOURNAL_DATA, "content": ""},
    },
    {
        "error_message_key": JournalErrorKey.DATE_BEFORE_TRIP_START,
        "journal_data": UI_JOURNAL_DATA,
        "date_from_trip": ("start_date", -1),
    },
    {
        "error_message_key": JournalErrorKey.DATE_AFTER_TRIP_END,
        "journal_data": UI_JOURNAL_DATA,
        "date_from_trip": ("end_date", 1),
    },
]

from typing import TypedDict


class TripDayData(TypedDict):
    date: str
    title: str


API_DAY_DATA: TripDayData = {
    "date": "2027-06-10",
    "title": "Day to edit",
}

UPDATED_DAY_DATA: TripDayData = {
    "date": "2027-06-15",
    "title": "Completely revised itinerary title",
}

UI_DAY_DATA: TripDayData = {
    "date": "2027-06-11",
    "title": "Day added in the UI",
}

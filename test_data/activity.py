from typing import TypedDict


class ActivityData(TypedDict):
    name: str
    location: str
    description: str


API_ACTIVITY_DATA: ActivityData = {
    "name": "Activity to edit",
    "location": "Lisbon",
    "description": "Created through the API",
}

UPDATED_ACTIVITY_DATA: ActivityData = {
    "name": "Belem Tower visit",
    "location": "Belem",
    "description": "Arrive early to avoid the queue",
}

UI_ACTIVITY_DATA: ActivityData = {
    "name": "Sintra day tour",
    "location": "Sintra",
    "description": "Pena Palace and the old town",
}

from typing import TypedDict

from messages import TripErrorKey


class TripData(TypedDict):
    name: str
    destination: str
    start_date: str
    end_date: str


VALID_TRIP_CREATION_DATA: TripData = {
    "name": "Automation QA Trip",
    "destination": "Portugal",
    "start_date": "2027-06-10",
    "end_date": "2027-06-15",
}

# each entry changes one value (name or destination) from the default valid data
VALID_TRIP_CREATION_CASES: list[TripData] = [
    {**VALID_TRIP_CREATION_DATA, "name": "A"},
    {**VALID_TRIP_CREATION_DATA, "destination": "B"},
]

LEAP_DAY_TRIP_CREATION_DATA: TripData = {
    "name": "Leap Year Trip",
    "destination": "Portugal",
    "start_date": "2028-02-29",
    "end_date": "2028-03-05",
}


NEGATIVE_TRIP_CREATION_CASES: list[dict] = [
    {
        "field_name": "name",
        "error_message_key": TripErrorKey.TRIP_NAME_REQUIRED,
        "trip_data": {
            "name": "",
            "destination": "Portugal",
            "start_date": "2027-06-10",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "name",
        "error_message_key": TripErrorKey.TRIP_NAME_REQUIRED,
        "trip_data": {
            "name": " ",
            "destination": "Portugal",
            "start_date": "2027-06-10",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "destination",
        "error_message_key": TripErrorKey.DESTINATION_REQUIRED,
        "trip_data": {
            "name": "Portugal Summer Trip",
            "destination": "",
            "start_date": "2027-06-10",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "destination",
        "error_message_key": TripErrorKey.DESTINATION_REQUIRED,
        "trip_data": {
            "name": "Portugal Spring Trip",
            "destination": " ",
            "start_date": "2027-06-10",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "start_date",
        "error_message_key": TripErrorKey.START_DATE_REQUIRED,
        "trip_data": {
            "name": "Lisbon Weekend",
            "destination": "Portugal",
            "start_date": "",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "end_date",
        "error_message_key": TripErrorKey.END_DATE_REQUIRED,
        "trip_data": {
            "name": "Portugal Beach Trip",
            "destination": "Portugal",
            "start_date": "2027-06-10",
            "end_date": "",
        },
    },
    # {
    #     "field_name": "start_date",
    #     "error_message_key": TripErrorKey.START_DATE_REQUIRED,
    #     "trip_data": {
    #         "name": "Porto City Trip",
    #         "destination": "Portugal",
    #         "start_date": "202-06-10",
    #         "end_date": "2027-06-15",
    #     },
    # },
    # {
    #     "field_name": "end_date",
    #     "error_message_key": TripErrorKey.END_DATE_REQUIRED,
    #     "trip_data": {
    #         "name": "Algarve Coast Trip",
    #         "destination": "Portugal",
    #         "start_date": "2027-06-10",
    #         "end_date": "202-06-15",
    #     },
    # },
    {
        "field_name": "start_date",
        "error_message_key": TripErrorKey.START_DATE_REQUIRED,
        "trip_data": {
            "name": "Madeira Island Trip",
            "destination": "Portugal",
            "start_date": "02027-06-10",
            "end_date": "2027-06-15",
        },
    },
    {
        "field_name": "end_date",
        "error_message_key": TripErrorKey.END_DATE_REQUIRED,
        "trip_data": {
            "name": "Lisbon History Trip",
            "destination": "Portugal",
            "start_date": "2027-06-10",
            "end_date": "02027-06-15",
        },
    },
    {
        "field_name": "end_date",
        "error_message_key": TripErrorKey.START_DATE_AFTER_END_DATE,
        "trip_data": {
            "name": "Porto Date Order Trip",
            "destination": "Portugal",
            "start_date": "2027-07-12",
            "end_date": "2027-07-11",
        },
    },
    {
        "field_name": "start_date",
        "error_message_key": TripErrorKey.START_DATE_IN_PAST,
        "trip_data": {
            "name": "Past Start Date Trip",
            "destination": "Portugal",
            "start_date": "2026-12-16",
            "end_date": "2026-12-17",
        },
    },
    {
        "field_name": "end_date",
        "error_message_key": TripErrorKey.END_DATE_TOO_FAR_IN_FUTURE,
        "trip_data": {
            "name": "Distant Future Trip",
            "destination": "Portugal",
            "start_date": "2026-12-17",
            "end_date": "2117-12-17",
        },
    },
]

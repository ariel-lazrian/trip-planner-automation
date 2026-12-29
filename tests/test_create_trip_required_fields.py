import allure
import pytest
from playwright.sync_api import Page, expect

from messages import (
    DATA_SUCCESS_MESSAGES,
    TRIP_ERROR_MESSAGES,
    TRIP_SUCCESS_MESSAGES,
    DataSuccessKey,
    TripSuccessKey,
)
from pages.all_pages import AllPages
from pages.trip_planner_page import TripPlannerPage
from utils.helpers import calculate_trip_duration, format_date_range
from test_data.trip_creation import (
    NEGATIVE_TRIP_CREATION_CASES,
    TripData,
    VALID_TRIP_CREATION_CASES,
    VALID_TRIP_CREATION_DATA,
)

# a newly created trip has no activities yet
_ACTIVITIES_COUNT = 0


@allure.feature("Trip creation")
class TestCreateTripRequiredFields:
    def test_create_trip_with_all_required_fields(self, all_pages: AllPages):
        trip_data = VALID_TRIP_CREATION_DATA
        expected_date_range = format_date_range(
            trip_data["start_date"], trip_data["end_date"]
        )
        duration_days = calculate_trip_duration(
            trip_data["start_date"], trip_data["end_date"]
        )
        expected_duration = f"{duration_days} days"

        all_pages.trip_planner_page.create_trip(**trip_data)
        # check first because the notification disappears after a few seconds
        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.TRIP_CREATED]
        )

        # after creation the app opens the trip details page
        details = all_pages.trip_details_page
        expect(details.trip_heading()).to_have_text(trip_data["name"])
        expect(details.trip_details_content).to_contain_text(trip_data["destination"])
        expect(details.trip_details_content).to_contain_text(expected_date_range)
        expect(details.trip_duration).to_have_text(expected_duration)

    @pytest.mark.parametrize("trip_data", VALID_TRIP_CREATION_CASES)
    def test_created_trip_appears_in_trips_list(
        self, all_pages: AllPages, trip_data: TripData
    ):
        expected_date_range = format_date_range(
            trip_data["start_date"], trip_data["end_date"]
        )
        duration_days = calculate_trip_duration(
            trip_data["start_date"], trip_data["end_date"]
        )
        expected_duration = f"{duration_days} days"
        expected_activities = f"{_ACTIVITIES_COUNT} activities"
        planner = all_pages.trip_planner_page
        trips_before = planner.get_trip_count()

        planner.create_trip(**trip_data, select_date=False)
        details = all_pages.trip_details_page
        expect(details.trip_heading()).to_have_text(trip_data["name"])
        details.back_to_trips()

        expect(planner.trip_cards_locator).to_have_count(trips_before + 1)

        card = planner.trip_card(trip_data["name"]).last
        expect(card).to_be_visible()
        expect(planner.trip_card_name(trip_data["name"]).last).to_have_text(
            trip_data["name"]
        )
        expect(card).to_contain_text(trip_data["destination"])
        expect(card).to_contain_text(expected_date_range)
        expect(card).to_contain_text(expected_duration)
        expect(card).to_contain_text(expected_activities)

    # case is the object that i can use in the test to get the data like case["error_message_key"]
    @pytest.mark.parametrize(
        "case",
        NEGATIVE_TRIP_CREATION_CASES,
    )
    def test_create_with_invalid_datad(
        self,
        trip_planner_page: TripPlannerPage,
        case: dict,
    ):
        if trip_planner_page.back_to_trips_button.is_visible():
            trip_planner_page.back_to_trips()

        trip_planner_page.create_trip(**case["trip_data"])
        error_message = trip_planner_page.trip_form.error_message_for(
            case["field_name"]
        )
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text(
            TRIP_ERROR_MESSAGES[case["error_message_key"]]
        )


@allure.feature("Trip editing")
class TestEditTrip:
    def test_edit_trip_created_via_api(
        self, page: Page, api_trip: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")

        updated_name = f"{api_trip['name']} edited"
        updated_destination = "Spain"
        all_pages.trip_planner_page.edit_trip(
            current_name=api_trip["name"],
            updated_name=updated_name,
            destination=updated_destination,
            start_date=api_trip["start_date"],
            end_date=api_trip["end_date"],
        )

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.TRIP_UPDATED]
        )

        planner = all_pages.trip_planner_page
        edited_card = planner.trip_card(updated_name).last
        expect(planner.trip_card_name(updated_name).last).to_have_text(updated_name)
        expect(edited_card).to_contain_text(updated_destination)
        expect(edited_card).to_contain_text(
            format_date_range(api_trip["start_date"], api_trip["end_date"])
        )
        duration_days = calculate_trip_duration(
            api_trip["start_date"], api_trip["end_date"]
        )
        expect(edited_card).to_contain_text(f"{duration_days} days")


@allure.feature("Data reset")
class TestResetData:
    def test_reset_data(self, page: Page, api_trip: dict, all_pages: AllPages) -> None:
        page.reload(wait_until="domcontentloaded")
        planner = all_pages.trip_planner_page
        expect(planner.trip_card(api_trip["name"])).to_be_visible()

        planner.reset_sample_data()

        expect(all_pages.notification_page.notification_text).to_have_text(
            DATA_SUCCESS_MESSAGES[DataSuccessKey.DATA_RESET]
        )
        # in v2 a reset leaves the trips list empty
        expect(planner.trip_cards_locator).to_have_count(0)

import allure
from playwright.sync_api import Page, expect

from messages import TRIP_SUCCESS_MESSAGES, TripSuccessKey
from pages.all_pages import AllPages
from test_data.activity import (
    API_ACTIVITY_DATA,
    UI_ACTIVITY_DATA,
    UPDATED_ACTIVITY_DATA,
)
from test_data.trip_day import API_DAY_DATA, UI_DAY_DATA, UPDATED_DAY_DATA
from utils.helpers import format_date


@allure.feature("Trip day and activity creation")
class TestAddDayAndActivity:
    def test_add_day(
        self, page: Page, api_trip: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page

        details.add_day(**UI_DAY_DATA)

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.DAY_ADDED]
        )
        day_card = details.get_day_card(UI_DAY_DATA["title"])
        expect(day_card).to_contain_text(UI_DAY_DATA["title"])
        expect(day_card).to_contain_text(format_date(UI_DAY_DATA["date"]))

    def test_add_activity(
        self, page: Page, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        trip = api_day["trip"]
        day_title = api_day["day"]["title"]

        all_pages.trip_planner_page.view_trip_details(trip["name"])
        details = all_pages.trip_details_page
        details.add_activity(day_name=day_title, **UI_ACTIVITY_DATA)

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_ADDED]
        )
        activity_card = details.get_activity_card(day_title, UI_ACTIVITY_DATA["name"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["name"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["location"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["description"])


@allure.feature("Trip day editing")
class TestEditDay:
    def test_edit_day_created_via_api(
        self, page: Page, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        trip = api_day["trip"]

        all_pages.trip_planner_page.view_trip_details(trip["name"])
        details = all_pages.trip_details_page
        details.edit_day(
            day_name=API_DAY_DATA["title"],
            date=UPDATED_DAY_DATA["date"],
            title=UPDATED_DAY_DATA["title"],
        )

        day_card = details.get_day_card(UPDATED_DAY_DATA["title"])
        expect(day_card).to_contain_text(UPDATED_DAY_DATA["title"])
        expect(day_card).to_contain_text(format_date(UPDATED_DAY_DATA["date"]))

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.DAY_UPDATED]
        )


@allure.feature("Activity editing")
class TestEditActivity:
    def test_edit_activity_created_via_api(
        self, page: Page, api_activity: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_activity["trip"]["name"])
        details = all_pages.trip_details_page
        day_title = API_DAY_DATA["title"]

        details.edit_activity(
            day_name=day_title,
            activity_name=API_ACTIVITY_DATA["name"],
            updated_name=UPDATED_ACTIVITY_DATA["name"],
            location=UPDATED_ACTIVITY_DATA["location"],
            description=UPDATED_ACTIVITY_DATA["description"],
        )

        # check first because the notification disappears after a few seconds
        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_UPDATED]
        )

        card = details.get_activity_card(day_title, UPDATED_ACTIVITY_DATA["name"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["name"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["location"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["description"])
        expect(
            details.get_activity_card(day_title, API_ACTIVITY_DATA["name"])
        ).to_have_count(0)


@allure.feature("Trip day deletion")
class TestDeleteDay:
    def test_delete_day_created_via_api(
        self, page: Page, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        trip = api_day["trip"]
        day_title = api_day["day"]["title"]

        all_pages.trip_planner_page.view_trip_details(trip["name"])
        details = all_pages.trip_details_page
        details.delete_day(day_title)

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.DAY_DELETED]
        )
        expect(details.get_day_card(day_title)).to_have_count(0)


@allure.feature("Activity deletion")
class TestDeleteActivity:
    def test_delete_activity_created_via_api(
        self, page: Page, api_activity: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        trip = api_activity["trip"]
        day_title = api_activity["day"]["title"]
        activity_name = api_activity["activity"]["name"]

        all_pages.trip_planner_page.view_trip_details(trip["name"])
        details = all_pages.trip_details_page
        details.delete_activity(day_title, activity_name)

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_DELETED]
        )
        expect(details.get_activity_card(day_title, activity_name)).to_have_count(0)

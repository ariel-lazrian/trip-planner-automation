import allure
from playwright.sync_api import Page, expect

from messages import TRIP_SUCCESS_MESSAGES, TripSuccessKey
from pages.all_pages import AllPages
from test_data.trip_day import UI_DAY_DATA, UPDATED_DAY_DATA
from utils.helpers import format_date


@allure.feature("Trip day creation")
class TestAddDay:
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


@allure.feature("Trip day editing")
class TestEditDay:
    def test_edit_day_created_via_api(
        self, page: Page, api_trip: dict, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")

        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page
        details.edit_day(
            day_name=api_day["title"],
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


@allure.feature("Trip day deletion")
class TestDeleteDay:
    def test_delete_day_created_via_api(
        self, page: Page, api_trip: dict, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        day_title = api_day["title"]

        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page
        details.delete_day(day_title)

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.DAY_DELETED]
        )
        expect(details.get_day_card(day_title)).to_have_count(0)

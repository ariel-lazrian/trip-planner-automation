import allure
from playwright.sync_api import Page, expect

from messages import TRIP_SUCCESS_MESSAGES, TripSuccessKey
from pages.all_pages import AllPages
from test_data.activity import UI_ACTIVITY_DATA, UPDATED_ACTIVITY_DATA


@allure.feature("Activity creation")
class TestAddActivity:
    def test_add_activity(
        self, page: Page, api_trip: dict, api_day: dict, all_pages: AllPages
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        day_title = api_day["title"]

        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page
        details.add_activity(day_name=day_title, **UI_ACTIVITY_DATA)

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_ADDED]
        )
        activity_card = details.get_activity_card(day_title, UI_ACTIVITY_DATA["name"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["name"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["location"])
        expect(activity_card).to_contain_text(UI_ACTIVITY_DATA["description"])


@allure.feature("Activity editing")
class TestEditActivity:
    def test_edit_activity_created_via_api(
        self,
        page: Page,
        api_trip: dict,
        api_day: dict,
        api_activity: dict,
        all_pages: AllPages,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page
        day_title = api_day["title"]

        details.edit_activity(
            day_name=day_title,
            activity_name=api_activity["name"],
            updated_name=UPDATED_ACTIVITY_DATA["name"],
            location=UPDATED_ACTIVITY_DATA["location"],
            description=UPDATED_ACTIVITY_DATA["description"],
        )

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_UPDATED]
        )

        card = details.get_activity_card(day_title, UPDATED_ACTIVITY_DATA["name"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["name"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["location"])
        expect(card).to_contain_text(UPDATED_ACTIVITY_DATA["description"])
        expect(
            details.get_activity_card(day_title, api_activity["name"])
        ).to_have_count(0)


@allure.feature("Activity deletion")
class TestDeleteActivity:
    def test_delete_activity_created_via_api(
        self,
        page: Page,
        api_trip: dict,
        api_day: dict,
        api_activity: dict,
        all_pages: AllPages,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        day_title = api_day["title"]
        activity_name = api_activity["name"]

        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        details = all_pages.trip_details_page
        details.delete_activity(day_title, activity_name)

        expect(all_pages.notification_page.notification).to_be_visible()
        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.ACTIVITY_DELETED]
        )
        expect(details.get_activity_card(day_title, activity_name)).to_have_count(0)

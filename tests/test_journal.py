import allure
import pytest
from playwright.sync_api import Page, expect

from messages import JOURNAL_ERROR_MESSAGES, TRIP_SUCCESS_MESSAGES, TripSuccessKey
from pages.all_pages import AllPages
from pages.journal_page import JournalPage
from test_data.journal import (
    NEGATIVE_JOURNAL_CASES,
    UI_JOURNAL_CASES,
    UI_JOURNAL_DATA,
    UPDATED_JOURNAL_DATA,
)
from utils.helpers import (
    format_date,
    format_trip_error,
    form_data_for_trip,
)


@allure.feature("Travel journal")
class TestJournal:
    @pytest.mark.parametrize(
        "journal_data",
        UI_JOURNAL_CASES,
        ids=lambda data: f"title-{len(data['title'])}-content-{len(data['content'])}",
    )
    def test_add_journal(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
        journal_data: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.add_journal(**journal_data)

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.JOURNAL_ADDED]
        )
        card = journal_page.journal_card(journal_data["title"])
        expect(card.root).to_be_visible()
        expect(card.title).to_have_text(journal_data["title"])
        expect(card.date).to_have_text(format_date(journal_data["date"]))
        expect(card.preview).to_contain_text(journal_data["content"])

    def test_edit_journal(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.edit_journal(
            current_title=api_journal["title"],
            **UPDATED_JOURNAL_DATA,
        )

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.JOURNAL_UPDATED]
        )
        card = journal_page.journal_card(UPDATED_JOURNAL_DATA["title"])
        expect(card.root).to_be_visible()
        expect(card.title).to_have_text(UPDATED_JOURNAL_DATA["title"])
        expect(card.date).to_have_text(format_date(UPDATED_JOURNAL_DATA["date"]))
        expect(card.preview).to_contain_text(UPDATED_JOURNAL_DATA["content"])
        expect(journal_page.journal_card(api_journal["title"]).root).to_have_count(0)

    def test_edit_journal_opens_full_content(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.click(journal_page.journal_card(api_journal["title"]).edit_button)

        expect(journal_page.title_field).to_have_value(api_journal["title"])
        expect(journal_page.date_field).to_have_value(api_journal["date"])
        expect(journal_page.content_field).to_have_value(api_journal["content"])

    def test_delete_journal(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.delete_journal(api_journal["title"])

        expect(all_pages.notification_page.notification_text).to_have_text(
            TRIP_SUCCESS_MESSAGES[TripSuccessKey.JOURNAL_DELETED]
        )
        expect(journal_page.journal_card(api_journal["title"]).root).to_have_count(0)

    def test_cancel_journal_add(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.cancel_add_journal(**UI_JOURNAL_DATA)

        expect(journal_page.form.form_modal).to_be_hidden()
        expect(journal_page.journal_card(UI_JOURNAL_DATA["title"]).root).to_have_count(0)

    def test_cancel_journal_edit(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.cancel_edit_journal(
            current_title=api_journal["title"],
            **UPDATED_JOURNAL_DATA,
        )

        expect(journal_page.form.form_modal).to_be_hidden()
        expect(journal_page.journal_card(api_journal["title"]).root).to_be_visible()
        expect(journal_page.journal_card(UPDATED_JOURNAL_DATA["title"]).root).to_have_count(0)

    def test_cancel_journal_deletion(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.cancel_journal_deletion(api_journal["title"])

        expect(journal_page.confirmation_dialog).to_be_hidden()
        expect(journal_page.journal_card(api_journal["title"]).root).to_be_visible()

    @pytest.mark.parametrize(
        "case",
        NEGATIVE_JOURNAL_CASES,
        ids=lambda case: case["error_message_key"],
    )
    def test_add_journal_with_invalid_data(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.add_journal(
            **form_data_for_trip(case, api_trip, "journal_data")
        )

        expected_error = format_trip_error(
            case["error_message_key"], api_trip, JOURNAL_ERROR_MESSAGES
        )
        expect(journal_page.form.form_modal).to_contain_text(
            expected_error,
            use_inner_text=True,
        )
        expect(journal_page.journals).to_have_count(0)

    @pytest.mark.parametrize(
        "case",
        NEGATIVE_JOURNAL_CASES,
        ids=lambda case: case["error_message_key"],
    )
    def test_edit_journal_with_invalid_data(
        self,
        page: Page,
        api_trip: dict,
        api_journal: dict,
        all_pages: AllPages,
        journal_page: JournalPage,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        journal_page.edit_journal(
            current_title=api_journal["title"],
            **form_data_for_trip(case, api_trip, "journal_data"),
        )

        expected_error = format_trip_error(
            case["error_message_key"], api_trip, JOURNAL_ERROR_MESSAGES
        )
        expect(journal_page.form.form_modal).to_contain_text(
            expected_error,
            use_inner_text=True,
        )

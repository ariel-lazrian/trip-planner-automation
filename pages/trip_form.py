from typing import Literal

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage
from utils.helpers import format_calendar_day, format_calendar_month, months_between


class TripForm(BasePage):
    """Shared trip form component for create and edit workflows."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.form = page.locator("#view-trip-form")
        self.name_field = self.form.locator("#field-name")
        self.destination_field = self.form.locator("#field-destination")
        self.start_date_field = self.form.locator("#field-start-date")
        self.end_date_field = self.form.locator("#field-end-date")
        self.create_button = self.form.get_by_role(
            "button", name="Create Trip", exact=True
        )
        self.save_changes_button = self.form.get_by_role(
            "button", name="Save Changes", exact=True
        )
        self.cancel_button = self.form.locator("#btn-cancel-form")
        self.start_date_calendar_button = self.form.get_by_test_id(
            "trip-start-date-calendar-btn"
        )
        self.end_date_calendar_button = self.form.get_by_test_id(
            "trip-end-date-calendar-btn"
        )
        self.calendar = self.form.get_by_role("dialog", name="Choose date")
        self.calendar_month = self.calendar.get_by_role("heading", level=3)
        self.next_month_button = self.calendar.get_by_role(
            "button", name="Next month", exact=True
        )
        self.previous_month_button = self.calendar.get_by_role(
            "button", name="Previous month", exact=True
        )

    def open_calendar(self, field: Literal["start", "end"]) -> None:
        calendar_button = (
            self.start_date_calendar_button
            if field == "start"
            else self.end_date_calendar_button
        )
        self.click(calendar_button)
        self.wait_until_visible(self.calendar)

    # The function calculates the difference between the month currently displayed in the calendar and the target month, 
    # then navigates to the target month using the Next or Previous button and verifies that the correct month is displayed.
    def go_to_month(self, iso_date: str) -> None:
        months = months_between(self.calendar_month.inner_text(), iso_date)
        nav_button = (
            self.next_month_button if months > 0 else self.previous_month_button
        )
        for _ in range(abs(months)):
            self.click(nav_button)
        expect(self.calendar_month).to_have_text(format_calendar_month(iso_date))

    def pick_day(self, iso_date: str) -> None:
        # day buttons are named like "June 10, 2027", not just "10"
        day_button = self.calendar.get_by_role(
            "button", name=format_calendar_day(iso_date), exact=True
        )
        self.click(day_button)

    def select_date_from_calendar(
        self, iso_date: str, field: Literal["start", "end"]
    ) -> None:
        self.open_calendar(field)
        self.go_to_month(iso_date)
        self.pick_day(iso_date)

    def fill_trip_form(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
        select_date: bool = False,
    ) -> None:
        self.fill(self.name_field, name)
        self.fill(self.destination_field, destination)
        if select_date:
            self.select_date_from_calendar(start_date, "start")
            self.select_date_from_calendar(end_date, "end")
        else:
            self.fill(self.start_date_field, start_date)
            self.fill(self.end_date_field, end_date)

    def error_message_for(
        self, field_name: Literal["name", "destination", "start_date", "end_date"]
    ) -> Locator:
        return self.form.locator(f"#err-{field_name}")

    def create_trip(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
        select_date: bool = False,
    ) -> None:
        self.fill_trip_form(name, destination, start_date, end_date, select_date)
        self.click(self.create_button)

    def save_changes(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
        select_date: bool = False,
    ) -> None:
        self.fill_trip_form(name, destination, start_date, end_date, select_date)
        self.click(self.save_changes_button)

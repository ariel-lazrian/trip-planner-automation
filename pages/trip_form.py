from typing import Literal

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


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

    def fill_trip_form(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
    ) -> None:
        self.fill(self.name_field, name)
        self.fill(self.destination_field, destination)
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
    ) -> None:
        self.fill_trip_form(name, destination, start_date, end_date)
        self.click(self.create_button)

    def save_changes(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
    ) -> None:
        self.fill_trip_form(name, destination, start_date, end_date)
        self.click(self.save_changes_button)

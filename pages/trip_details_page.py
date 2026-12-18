from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.trip_form import TripForm

# make this page like the page in the trip_planner
# so every functin does one purpose and not just one click or small operation


class TripDetailsPage(BasePage):
    """Page object for itinerary days, activities, and their dialogs."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.form_dialog = page.locator("#form-modal")
        self.confirmation_dialog = page.locator("#confirm-modal")
        self.trip_details_content = page.locator("#trip-details-content")
        self.trip_heading_locator = (
            self.trip_details_content.get_by_role("heading").first
        )
        self.trip_duration = self.trip_details_content.get_by_text(
            "Duration", exact=True
        ).locator("xpath=following-sibling::div[1]")
        self.back_to_trips_button = page.get_by_role(
            "button", name="Back to Trips", exact=True
        )
        self.edit_trip_button = page.get_by_test_id("details-edit-btn")

        self.add_day_button = page.get_by_test_id("add-day-btn")
        self.day_cards_locator = page.locator("#days-container > *")
        self.activity_card_selector = '[data-testid="activity-card"]'
        self.activity_name_selector = '[data-testid="activity-name"]'
        self.add_activity_button_selector = '[data-testid="add-activity-btn"]'
        self.edit_day_button_selector = '[data-testid="edit-day-btn"]'
        self.delete_day_button_selector = '[data-testid="delete-day-btn"]'
        self.edit_activity_button_selector = '[data-testid="edit-activity-btn"]'
        self.delete_activity_button_selector = '[data-testid="delete-activity-btn"]'
        self.date_field = self.form_dialog.locator("#modal-field-date")
        self.day_title_field = self.form_dialog.locator("#modal-field-title")
        self.activity_name_field = self.form_dialog.locator("#modal-field-name")
        self.activity_location_field = self.form_dialog.locator("#modal-field-location")
        self.activity_description_field = self.form_dialog.locator(
            "#modal-field-description"
        )
        self.add_day_submit_button = self.form_dialog.get_by_role(
            "button", name="Add Day", exact=True
        )
        self.add_activity_submit_button = self.form_dialog.get_by_role(
            "button", name="Add Activity", exact=True
        )
        self.save_changes_button = self.form_dialog.get_by_role(
            "button", name="Save Changes", exact=True
        )
        self.form_cancel_button = self.form_dialog.get_by_role(
            "button", name="Cancel", exact=True
        )
        self.confirmation_cancel_button = self.confirmation_dialog.get_by_role(
            "button", name="Cancel", exact=True
        )
        self.delete_activity_confirmation_button = self.confirmation_dialog.get_by_role(
            "button", name="Delete", exact=True
        )
        self.delete_day_confirmation_button = self.confirmation_dialog.get_by_role(
            "button", name="Delete Day", exact=True
        )
        self.trip_form = TripForm(page)

    def trip_heading(self) -> Locator:
        return self.trip_heading_locator

    def back_to_trips(self) -> None:
        self.click(self.back_to_trips_button)

    def edit_trip(
        self,
        updated_name: str,
        destination: str,
        start_date: str,
        end_date: str,
    ) -> None:
        self.click(self.edit_trip_button)
        self.trip_form.save_changes(updated_name, destination, start_date, end_date)

    def get_day_card(self, day_name: str) -> Locator:
        return self.filter(self.day_cards_locator, day_name)

    def get_day_count(self) -> int:
        return self.count_elements(self.day_cards_locator)

    def get_activity_cards(self, day_name: str) -> Locator:
        return self.get_day_card(day_name).locator(self.activity_card_selector)

    def get_activity_count(self) -> int:
        return self.count_elements(
            self.day_cards_locator.locator(self.activity_card_selector)
        )

    def get_activity_card(self, day_name: str, activity_name: str) -> Locator:
        return self.filter(self.get_activity_cards(day_name), activity_name)

    def get_activity_title(self, day_name: str) -> list[str]:
        return self.get_all_inner_texts(
            self.get_activity_cards(day_name).locator(self.activity_name_selector)
        )

    def fill_day_form(self, date: str, title: str) -> None:
        self.fill(self.date_field, date)
        self.fill(self.day_title_field, title)

    def day_form_values(self) -> dict[str, str]:
        return {
            "date": self.date_field.input_value(),
            "title": self.day_title_field.input_value(),
        }

    def fill_activity_form(self, name: str, location: str, description: str) -> None:
        self.fill(self.activity_name_field, name)
        self.fill(self.activity_location_field, location)
        self.fill(self.activity_description_field, description)

    def add_day(self, date: str, title: str) -> None:
        self.click(self.add_day_button)
        self.fill_day_form(date, title)
        self.click(self.add_day_submit_button)

    def edit_day(self, day_name: str, date: str, title: str) -> None:
        self.click(self.get_day_card(day_name).locator(self.edit_day_button_selector))
        self.fill_day_form(date, title)
        self.click(self.save_changes_button)

    def delete_day(self, day_name: str) -> None:
        self.click(self.get_day_card(day_name).locator(self.delete_day_button_selector))
        self.click(self.delete_day_confirmation_button)

    def cancel_day_deletion(self, day_name: str) -> None:
        self.click(self.get_day_card(day_name).locator(self.delete_day_button_selector))
        self.click(self.confirmation_cancel_button)

    def add_activity(
        self, day_name: str, name: str, location: str, description: str
    ) -> None:
        self.click(self.get_day_card(day_name).locator(self.add_activity_button_selector))
        self.fill_activity_form(name, location, description)
        self.click(self.add_activity_submit_button)

    def edit_activity(
        self,
        day_name: str,
        activity_name: str,
        updated_name: str,
        location: str,
        description: str,
    ) -> None:
        self.click(
            self.get_activity_card(day_name, activity_name).locator(
                self.edit_activity_button_selector
            )
        )
        self.fill_activity_form(updated_name, location, description)
        self.click(self.save_changes_button)

    def delete_activity(self, day_name: str, activity_name: str) -> None:
        self.click(
            self.get_activity_card(day_name, activity_name).locator(
                self.delete_activity_button_selector
            )
        )
        self.click(self.delete_activity_confirmation_button)

    def cancel_activity_deletion(self, day_name: str, activity_name: str) -> None:
        self.click(
            self.get_activity_card(day_name, activity_name).locator(
                self.delete_activity_button_selector
            )
        )
        self.click(self.confirmation_cancel_button)

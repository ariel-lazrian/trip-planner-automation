from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.trip_form import TripForm


class TripPlannerPage(BasePage):
    """Page object for the trips list and trip forms."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.my_trips_heading = page.get_by_role("heading", name="My Trips", exact=True)
        self.create_trip_button = page.get_by_test_id("create-trip-btn")
        self.trip_cards_locator = page.locator("#trips-grid > *")
        self.view_trip_button_selector = '[data-testid="view-trip-btn"]'
        self.edit_trip_button_selector = '[data-testid="edit-trip-btn"]'
        self.delete_trip_button_selector = '[data-testid="delete-trip-btn"]'
        self.cancel_trip_form_button = page.locator("#btn-cancel-form")
        self.back_to_trips_button = page.get_by_role(
            "button", name="Back to Trips", exact=True
        )
        self.reset_data_button = page.get_by_test_id("btn-reset-data")
        self.confirmation_dialog = page.locator("#confirm-modal")
        self.confirmation_cancel_button = self.confirmation_dialog.get_by_role(
            "button", name="Cancel", exact=True
        )
        self.delete_trip_confirmation_button = self.confirmation_dialog.get_by_role(
            "button", name="Delete", exact=True
        )
        self.reset_confirmation_button = self.confirmation_dialog.get_by_role(
            "button", name="Reset Data", exact=True
        )
        self.trip_details_content = page.locator("#trip-details-content")
        self.trip_details_heading = self.trip_details_content.get_by_role(
            "heading"
        ).first
        self.trip_form = TripForm(page)

    def trip_card(self, trip_name: str) -> Locator:
        return self.filter(self.trip_cards_locator, trip_name)

    def trip_card_name(self, trip_name: str) -> Locator:
        return self.trip_card(trip_name).get_by_test_id("trip-name")

    def get_trip_count(self) -> int:
        
        return self.count_elements(self.trip_cards_locator)

    def view_trip_details(self, trip_name: str) -> str:
        self.click(self.trip_card(trip_name).locator(self.view_trip_button_selector))
        self.wait_until_visible(self.trip_details_heading)
        return self.trip_details_content.inner_text()

    def create_trip(
        self,
        name: str,
        destination: str,
        start_date: str,
        end_date: str,
        select_date: bool = False,
    ) -> None:
        self.click(self.create_trip_button)
        self.trip_form.create_trip(
            name, destination, start_date, end_date, select_date
        )


        

    def cancel_trip_creation(self) -> None:
        self.click(self.create_trip_button)
        self.click(self.cancel_trip_form_button)

    def edit_trip(
        self,
        current_name: str,
        updated_name: str,
        destination: str,
        start_date: str,
        end_date: str,
        select_date: bool = False,
    ) -> None:
        self.click(self.trip_card(current_name).locator(self.edit_trip_button_selector))
        self.trip_form.save_changes(
            updated_name, destination, start_date, end_date, select_date
        )

    def cancel_trip_edit(self, current_name: str) -> None:
        self.click(self.trip_card(current_name).locator(self.edit_trip_button_selector))
        self.click(self.cancel_trip_form_button)

    def delete_trip(self, trip_name: str) -> None:
        self.click(self.trip_card(trip_name).locator(self.delete_trip_button_selector))
        self.click(self.delete_trip_confirmation_button)

    def back_to_trips(self) -> None:
        self.back_to_trips_button.click()

    def return_to_main_page(self) -> None:
        """Leave any open dialog, form or details view and land on the trips list."""
        # The dialog overlays any view, so it is handled independently.
        if self.confirmation_dialog.is_visible():
            self.confirmation_cancel_button.click()

        # The form and the details view are mutually exclusive, so stop at the first match.
        if self.my_trips_heading.is_visible():
            return
        if self.cancel_trip_form_button.is_visible():
            self.cancel_trip_form_button.click()
        elif self.back_to_trips_button.is_visible():
            self.back_to_trips_button.click()
        self.wait_until_visible(self.my_trips_heading)

    def reset_sample_data(self) -> None:
        self.click(self.reset_data_button)
        self.click(self.reset_confirmation_button)

    def cancel_reset_data(self) -> None:
        self.click(self.reset_data_button)
        self.click(self.confirmation_cancel_button)

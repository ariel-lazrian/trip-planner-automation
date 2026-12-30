from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.form_modal import FormModal


class BudgetSection(BasePage):
    """Budget section of the trip details page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.edit_budget_button = page.get_by_role(
            "button", name="Edit Budget", exact=True
        )
        self.budget_amount = page.get_by_test_id("budget-amount")
        self.budget_currency = page.get_by_test_id("budget-currency")
        self.budget_spent = page.get_by_test_id("budget-spent")
        self.budget_remaining = page.get_by_test_id("budget-remaining")
        self.over_budget_badge = page.get_by_test_id("budget-over-budget")

        # edit budget dialog
        self.form = FormModal(page)
        self.budget_field = self.form.form_modal.locator("#modal-field-budget")
        self.currency_field = self.form.form_modal.locator("#modal-field-currency")

    def get_budget_error(self, message: str) -> Locator:
        return self.form.form_modal.get_by_text(message, exact=True)

    def edit_budget(self, amount: str, currency: str | None = None) -> None:
        """Set the trip budget. The currency stays as it is unless one is given."""
        self.click(self.edit_budget_button)
        self.fill(self.budget_field, amount)
        if currency:
            self.currency_field.select_option(currency)
        self.click(self.form.submit_button)

    def cancel_budget_edit(self, amount: str) -> None:
        self.click(self.edit_budget_button)
        self.fill(self.budget_field, amount)
        self.click(self.form.cancel_button)

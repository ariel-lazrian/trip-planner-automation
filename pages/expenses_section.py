from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage
from pages.form_modal import FormModal


class ExpensesSection(BasePage):
    """Expenses section of the trip details page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.add_expense_button = page.locator("#btn-add-expense")
        self.expense_list = page.get_by_test_id("expense-list")
        self.expense_rows = self.expense_list.get_by_test_id("expense-row")

        # cells and buttons of a row, use inside one row:
        # expense_row(description).locator(category_cell)
        self.description_cell = page.get_by_test_id("expense-description-text")
        self.category_cell = page.get_by_test_id("expense-category-badge")
        self.amount_cell = page.get_by_test_id("expense-amount-text")
        self.date_cell = page.get_by_test_id("expense-date-text")
        self.edit_expense_button = page.get_by_test_id("edit-expense-btn")
        self.delete_expense_button = page.get_by_test_id("delete-expense-btn")

        # add and edit expense dialog
        self.form = FormModal(page)
        self.description_field = self.form.form_modal.locator(
            "#modal-field-description"
        )
        self.category_field = self.form.form_modal.locator("#modal-field-category")
        self.amount_field = self.form.form_modal.locator("#modal-field-amount")
        self.currency_field = self.form.form_modal.locator("#modal-field-currency")
        self.date_field = self.form.form_modal.locator("#modal-field-date")

        # delete confirmation dialog
        self.confirmation_dialog = page.locator("#confirm-modal")
        self.confirm_delete_button = self.confirmation_dialog.get_by_role(
            "button", name="Delete Expense", exact=True
        )
        self.cancel_delete_button = self.confirmation_dialog.get_by_role(
            "button", name="Cancel", exact=True
        )

    def expense_row(self, description: str) -> Locator:
        return self.filter(self.expense_rows, description)

    def fill_expense_form(
        self, description: str, category: str, amount: str, date: str
    ) -> None:
        # the currency is locked to the trip currency, so it is not filled
        self.fill(self.description_field, description)
        self.category_field.select_option(category)
        self.fill(self.amount_field, amount)
        self.fill(self.date_field, date)

    def add_expense(
        self, description: str, category: str, amount: str, date: str
    ) -> None:
        self.click(self.add_expense_button)
        self.fill_expense_form(description, category, amount, date)
        self.click(self.form.submit_button)

    def edit_expense(
        self,
        current_description: str,
        description: str,
        category: str,
        amount: str,
        date: str,
    ) -> None:
        self.click(self.expense_row(current_description).locator(self.edit_expense_button))
        # the app loads the saved values after opening; filling earlier gets overwritten
        expect(self.description_field).to_have_value(current_description)
        self.fill_expense_form(description, category, amount, date)
        self.click(self.form.submit_button)

    def delete_expense(self, description: str) -> None:
        self.click(self.expense_row(description).locator(self.delete_expense_button))
        self.click(self.confirm_delete_button)

    def cancel_expense_deletion(self, description: str) -> None:
        self.click(self.expense_row(description).locator(self.delete_expense_button))
        self.click(self.cancel_delete_button)

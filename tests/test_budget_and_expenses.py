import allure
from playwright.sync_api import Page, expect

from messages import BUDGET_SUCCESS_MESSAGES, BudgetSuccessKey
from pages.all_pages import AllPages
from pages.budget_section import BudgetSection
from pages.expenses_section import ExpensesSection
from test_data.expense import (
    CANCELLED_BUDGET,
    NEW_BUDGET,
    UI_EXPENSE_DATA,
    UPDATED_EXPENSE_DATA,
)
from utils.helpers import format_date


@allure.feature("Expenses")
class TestExpenses:
    def test_add_expense(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.add_expense(**UI_EXPENSE_DATA)

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.EXPENSE_ADDED]
        )
        row = expenses_section.expense_row(UI_EXPENSE_DATA["description"])
        expect(row.locator(expenses_section.description_cell)).to_have_text(
            UI_EXPENSE_DATA["description"]
        )
        expect(row.locator(expenses_section.category_cell)).to_have_text(
            UI_EXPENSE_DATA["category"]
        )
        # question if to test the format and how it looks in the site here
        expect(row.locator(expenses_section.amount_cell)).to_contain_text(
            UI_EXPENSE_DATA["amount"]
        )
        expect(row.locator(expenses_section.date_cell)).to_have_text(
            format_date(UI_EXPENSE_DATA["date"])
        )

    def test_edit_expense(
        self,
        page: Page,
        api_trip: dict,
        api_expense: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.edit_expense(
            current_description=api_expense["description"],
            **UPDATED_EXPENSE_DATA,
        )

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.EXPENSE_UPDATED]
        )
        row = expenses_section.expense_row(UPDATED_EXPENSE_DATA["description"])
        expect(row.locator(expenses_section.description_cell)).to_have_text(
            UPDATED_EXPENSE_DATA["description"]
        )
        expect(row.locator(expenses_section.category_cell)).to_have_text(
            UPDATED_EXPENSE_DATA["category"]
        )
        expect(row.locator(expenses_section.amount_cell)).to_contain_text(
            UPDATED_EXPENSE_DATA["amount"]
        )
        expect(row.locator(expenses_section.date_cell)).to_have_text(
            format_date(UPDATED_EXPENSE_DATA["date"])
        )

    def test_delete_expense(
        self,
        page: Page,
        api_trip: dict,
        api_expense: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        description = api_expense["description"]

        expenses_section.delete_expense(description)

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.EXPENSE_DELETED]
        )
        expect(expenses_section.expense_row(description)).to_have_count(0)

    def test_cancel_expense_deletion(
        self,
        page: Page,
        api_trip: dict,
        api_expense: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        description = api_expense["description"]

        expenses_section.cancel_expense_deletion(description)

        expect(expenses_section.confirmation_dialog).to_be_hidden()
        expect(expenses_section.expense_row(description)).to_be_visible()


@allure.feature("Budget")
class TestBudget:
    def test_edit_budget(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        budget_section.edit_budget(NEW_BUDGET)

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.BUDGET_UPDATED]
        )
        expect(budget_section.budget_amount).to_contain_text("1,000")

    def test_cancel_budget_edit(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        expect(budget_section.budget_amount).to_be_visible()
        amount_before = budget_section.budget_amount.inner_text()

        budget_section.cancel_budget_edit(CANCELLED_BUDGET)

        expect(budget_section.form.form_modal).to_be_hidden()
        expect(budget_section.budget_amount).to_have_text(amount_before)

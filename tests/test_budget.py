import allure
import pytest
from playwright.sync_api import Page, expect

from messages import (
    BUDGET_ERROR_MESSAGES,
    BUDGET_SUCCESS_MESSAGES,
    BudgetSuccessKey,
)
from pages.all_pages import AllPages
from pages.budget_section import BudgetSection
from pages.expenses_section import ExpensesSection
from test_data.expense import (
    BUDGET_AFTER_EXPENSE_DATA,
    BUDGET_DATA,
    BUDGET_EDIT_CASES,
    BUDGET_VALIDATION_CASES,
    CURRENCY_SYMBOLS,
)


@allure.feature("Budget")
class TestBudget:
    @pytest.mark.parametrize(
        "case",
        BUDGET_EDIT_CASES,
        ids=lambda case: f"{len(case['amount'])}-digits",
    )
    def test_edit_budget(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        budget_section.edit_budget(case["amount"])

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.BUDGET_UPDATED]
        )
        expect(budget_section.budget_amount).to_contain_text(case["displayed_amount"])

    def test_edit_budget_after_expense_added_via_api(
        self,
        page: Page,
        api_trip: dict,
        api_budget: dict,
        api_expense: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expense_row = expenses_section.expense_row(api_expense["description"])
        expect(expense_row.root).to_be_visible()

        old_symbol = CURRENCY_SYMBOLS[api_budget["currency"]]
        expect(expense_row.amount).to_contain_text(old_symbol)

        budget_section.edit_budget(
            BUDGET_AFTER_EXPENSE_DATA["amount"],
            currency=BUDGET_AFTER_EXPENSE_DATA["currency"],
        )

        expect(budget_section.budget_currency).to_contain_text(
            BUDGET_AFTER_EXPENSE_DATA["currency"]
        )
        expect(budget_section.budget_amount).to_contain_text(
            BUDGET_AFTER_EXPENSE_DATA["displayed_amount"]
        )
        new_symbol = CURRENCY_SYMBOLS[BUDGET_AFTER_EXPENSE_DATA["currency"]]
        expect(expense_row.amount).to_contain_text(new_symbol)
        expect(expense_row.amount).not_to_contain_text(old_symbol)

    @pytest.mark.parametrize(
        "case",
        BUDGET_VALIDATION_CASES,
        ids=lambda case: case["error_message_key"],
    )
    def test_budget_with_invalid_data(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        expect(budget_section.budget_amount).to_be_visible()
        amount_before = budget_section.budget_amount.inner_text()

        budget_section.edit_budget(**case["budget_data"])

        expected_error = BUDGET_ERROR_MESSAGES[case["error_message_key"]]
        expect(budget_section.get_budget_error(expected_error)).to_be_visible()
        # the invalid budget was not saved
        expect(budget_section.budget_amount).to_have_text(amount_before)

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

        budget_section.cancel_budget_edit(BUDGET_DATA["cancelled_amount"])

        expect(budget_section.form.form_modal).to_be_hidden()
        expect(budget_section.budget_amount).to_have_text(amount_before)

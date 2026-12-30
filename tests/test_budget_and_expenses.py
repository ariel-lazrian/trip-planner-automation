import allure
import pytest
from playwright.sync_api import Page, expect

from messages import (
    BUDGET_SUCCESS_MESSAGES,
    BUDGET_ERROR_MESSAGES,
    BudgetErrorKey,
    EXPENSE_ERROR_MESSAGES,
    BudgetSuccessKey,
)
from pages.all_pages import AllPages
from pages.budget_section import BudgetSection
from pages.expenses_section import ExpensesSection
from test_data.expense import (
    BUDGET_DATA,
    BUDGET_EDIT_CASES,
    BUDGET_VALIDATION_CASES,
    CURRENCY_SYMBOLS,
    EURO_BUDGET_DATA,
    NEGATIVE_EXPENSE_CASES,
    OVER_BUDGET_EXPENSE_DATA,
    UI_EURO_EXPENSE_DATA,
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
        api_budget: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.add_expense(**UI_EXPENSE_DATA)

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.EXPENSE_ADDED]
        )
        row = expenses_section.expense_row(UI_EXPENSE_DATA["description"])
        expect(row.description).to_have_text(UI_EXPENSE_DATA["description"])
        expect(row.category).to_have_text(UI_EXPENSE_DATA["category"])
        # question if to test the format and how it looks in the site here
        expect(row.amount).to_contain_text(UI_EXPENSE_DATA["amount"])
        expect(row.date).to_have_text(format_date(UI_EXPENSE_DATA["date"]))
        expect(expenses_section.expense_rows).to_have_count(1)

        # the expense is counted as spent and reduced from the budget
        symbol = CURRENCY_SYMBOLS[api_budget["currency"]]
        spent = float(UI_EXPENSE_DATA["amount"])
        remaining = api_budget["budget"] - spent
        expect(budget_section.budget_spent).to_contain_text(f"{symbol}{spent:,.2f}")
        expect(budget_section.budget_remaining).to_contain_text(
            f"{symbol}{remaining:,.2f}"
        )

    def test_add_expense_over_budget(
        self,
        page: Page,
        api_trip: dict,
        api_budget: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.add_expense(**OVER_BUDGET_EXPENSE_DATA)

        symbol = CURRENCY_SYMBOLS[api_budget["currency"]]
        spent = float(OVER_BUDGET_EXPENSE_DATA["amount"])
        over = spent - api_budget["budget"]
        expect(budget_section.over_budget_badge).to_be_visible()
        expect(budget_section.budget_spent).to_contain_text(f"{symbol}{spent:,.2f}")
        # the remaining amount is negative when the budget is exceeded
        expect(budget_section.budget_remaining).to_contain_text(f"-{symbol}{over:,.2f}")
        expect(budget_section.budget_remaining).to_have_css(
            "color",
            "rgb(220, 38, 38)",
        )
        expect(budget_section.over_budget_badge).to_contain_text("Over Budget")

    def test_add_expense_in_euro(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        expenses_section: ExpensesSection,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])
        # prepare: the trip uses euro, because an expense always uses the trip currency
        budget_section.edit_budget(**EURO_BUDGET_DATA)
        expect(budget_section.budget_currency).to_contain_text(
            EURO_BUDGET_DATA["currency"]
        )

        expenses_section.add_expense(**UI_EURO_EXPENSE_DATA)

        row = expenses_section.expense_row(UI_EURO_EXPENSE_DATA["description"])
        expect(row.amount).to_contain_text(UI_EURO_EXPENSE_DATA["amount"])
        expect(row.amount).to_contain_text(
            CURRENCY_SYMBOLS[EURO_BUDGET_DATA["currency"]]
        )

    @pytest.mark.parametrize(
        "case", NEGATIVE_EXPENSE_CASES, ids=lambda case: case["error_message_key"]
    )
    def test_add_expense_with_invalid_data(
        self,
        page: Page,
        api_trip: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.add_expense(**case["expense_data"])

        trip_start = format_date(api_trip["start_date"])
        trip_end = format_date(api_trip["end_date"])
        expected_error = EXPENSE_ERROR_MESSAGES[case["error_message_key"]]
        # When it would stop being good: if more messages needed different values,
        #  such as the trip's end date or a maximum amount.
        # The line would keep growing with values that most cases don't use. At that point, I'd move the date cases into their own test:

        expect(expenses_section.form.form_modal).to_contain_text(
            expected_error.format(trip_start=trip_start, trip_end=trip_end),
            use_inner_text=True,
        )
        # the invalid expense was not saved
        expect(expenses_section.expense_rows).to_have_count(0)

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
        expect(row.description).to_have_text(UPDATED_EXPENSE_DATA["description"])
        expect(row.category).to_have_text(UPDATED_EXPENSE_DATA["category"])
        expect(row.amount).to_contain_text(UPDATED_EXPENSE_DATA["amount"])
        expect(row.date).to_have_text(format_date(UPDATED_EXPENSE_DATA["date"]))

    @pytest.mark.parametrize(
        "case", NEGATIVE_EXPENSE_CASES, ids=lambda case: case["error_message_key"]
    )
    def test_edit_expense_with_invalid_data(
        self,
        page: Page,
        api_trip: dict,
        api_expense: dict,
        all_pages: AllPages,
        expenses_section: ExpensesSection,
        case: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.edit_expense(
            current_description=api_expense["description"],
            **case["expense_data"],
        )

        trip_start = format_date(api_trip["start_date"])
        trip_end = format_date(api_trip["end_date"])
        expected_error = EXPENSE_ERROR_MESSAGES[case["error_message_key"]]
        expect(expenses_section.form.form_modal).to_contain_text(
            expected_error.format(trip_start=trip_start, trip_end=trip_end),
            use_inner_text=True,
        )
        # the expense was not changed
        original_row = expenses_section.expense_row(api_expense["description"])
        expect(original_row.root).to_be_visible()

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
        expect(expenses_section.expense_row(description).root).to_have_count(0)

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
        expect(expenses_section.expense_row(description).root).to_be_visible()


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
        expect(budget_section.budget_amount).to_contain_text(
            case["displayed_amount"]
        )


        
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

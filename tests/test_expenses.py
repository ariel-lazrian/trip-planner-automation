import allure
import pytest
from playwright.sync_api import Page, expect

from messages import (
    EXPENSE_ERROR_MESSAGES,
    BUDGET_SUCCESS_MESSAGES,
    BudgetSuccessKey,
)
from pages.all_pages import AllPages
from pages.budget_section import BudgetSection
from pages.expenses_section import ExpensesSection
from test_data.expense import (
    CURRENCY_SYMBOLS,
    EURO_BUDGET_DATA,
    NEGATIVE_EXPENSE_CASES,
    OVER_BUDGET_EXPENSE_DATA,
    UI_EURO_EXPENSE_DATA,
    UI_EXPENSE_CASES,
    UPDATED_EXPENSE_DATA,
)
from utils.helpers import (
    form_data_for_trip,
    format_date,
    format_trip_error,
)


@allure.feature("Expenses")
class TestExpenses:
    @pytest.mark.parametrize(
        "expense_data",
        UI_EXPENSE_CASES,
        ids=lambda expense_data: (
            f"{len(expense_data['description'])}-character-description"
        ),
    )
    def test_add_expense(
        self,
        page: Page,
        api_trip: dict,
        api_budget: dict,
        all_pages: AllPages,
        budget_section: BudgetSection,
        expenses_section: ExpensesSection,
        expense_data: dict,
    ) -> None:
        page.reload(wait_until="domcontentloaded")
        all_pages.trip_planner_page.view_trip_details(api_trip["name"])

        expenses_section.add_expense(**expense_data)

        expect(all_pages.notification_page.notification_text).to_have_text(
            BUDGET_SUCCESS_MESSAGES[BudgetSuccessKey.EXPENSE_ADDED]
        )
        row = expenses_section.expense_row(expense_data["description"])
        expect(row.description).to_have_text(expense_data["description"])
        expect(row.category).to_have_text(expense_data["category"])
        # question if to test the format and how it looks in the site here
        expect(row.amount).to_contain_text(expense_data["amount"])
        expect(row.date).to_have_text(format_date(expense_data["date"]))
        expect(expenses_section.expense_rows).to_have_count(1)

        # the expense is counted as spent and reduced from the budget
        symbol = CURRENCY_SYMBOLS[api_budget["currency"]]
        spent = float(expense_data["amount"])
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

        expenses_section.add_expense(
            **form_data_for_trip(case, api_trip, "expense_data")
        )

        expected_error = format_trip_error(
            case["error_message_key"], api_trip, EXPENSE_ERROR_MESSAGES
        )
        # When it would stop being good: if more messages needed different values,
        #  such as the trip's end date or a maximum amount.
        # The line would keep growing with values that most cases don't use. At that point, I'd move the date cases into their own test:

        expect(expenses_section.form.form_modal).to_contain_text(
            expected_error,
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
            **form_data_for_trip(case, api_trip, "expense_data"),
        )

        expected_error = format_trip_error(
            case["error_message_key"], api_trip, EXPENSE_ERROR_MESSAGES
        )
        expect(expenses_section.form.form_modal).to_contain_text(
            expected_error,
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

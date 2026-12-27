import pytest
from playwright.sync_api import expect

from messages import CREATE_ACCOUNT_ERROR_MESSAGES
from pages.all_pages import AllPages
from pages.create_account import CreateAccountPage
from pages.login import LoginPage
from test_data.account import (
    NEGATIVE_ACCOUNT_CASES,
    NEGATIVE_LOGIN_CASES,
    NEW_ACCOUNT_DATA,
)


@pytest.mark.guest
class TestCreateAccountAndLogin:
    def test_create_account(
        self, login_page: LoginPage, create_account_page: CreateAccountPage
    ) -> None:
        login_page.click_create_one()
        create_account_page.create_account(**NEW_ACCOUNT_DATA)

    @pytest.mark.parametrize(
        "case",
        NEGATIVE_ACCOUNT_CASES,
    )
    def test_create_account_with_invalid_data(
        self,
        login_page: LoginPage,
        create_account_page: CreateAccountPage,
        case: dict,
    ) -> None:
        login_page.click_create_one()
        create_account_page.create_account(**case["account_data"])

        expect(create_account_page.form).to_contain_text(
            CREATE_ACCOUNT_ERROR_MESSAGES[case["error_message_key"]]
        )

    def test_login(
        self, registered_user: dict[str, str], login_page: LoginPage
    ) -> None:
        login_page.login(registered_user["email"], registered_user["password"])

    @pytest.mark.parametrize("case", NEGATIVE_LOGIN_CASES)
    def test_login_with_invalid_data(self, login_page: LoginPage, case: dict) -> None:
        login_page.login(case["email"], case["password"])

        expect(login_page.form).to_contain_text(case["error_message"])

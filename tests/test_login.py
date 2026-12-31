import pytest
from playwright.sync_api import expect

from pages.login import LoginPage
from test_data.account import NEGATIVE_LOGIN_CASES


@pytest.mark.guest
class TestLogin:
    def test_login(
        self, registered_user: dict[str, str], login_page: LoginPage
    ) -> None:
        login_page.login(registered_user["email"], registered_user["password"])

    @pytest.mark.parametrize("case", NEGATIVE_LOGIN_CASES)
    def test_login_with_invalid_data(self, login_page: LoginPage, case: dict) -> None:
        login_page.login(case["email"], case["password"])

        expect(login_page.form).to_contain_text(case["error_message"])

from playwright.sync_api import Page

from pages.base_page import BasePage


class CreateAccountPage(BasePage):
    """Page object for registering a new account."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading = page.get_by_role("heading", name="Create Account", exact=True)
        # Entry points from the header and from the sign-in screen.
        self.header_register_button = page.get_by_role(
            "button", name="Register", exact=True
        )
        self.create_one_button = page.get_by_role(
            "button", name="Create one", exact=True
        )
        self.header_login_button = page.get_by_role(
            "button", name="Login", exact=True
        )
        # Scoped to this form: the sign-in form has the same email placeholder.
        self.form = page.locator("form").filter(
            has=page.get_by_placeholder("Jane Doe")
        )
        self.full_name_field = self.form.get_by_placeholder("Jane Doe")
        self.email_field = self.form.get_by_placeholder("you@example.com")
        self.password_field = self.form.get_by_placeholder("Min 6 characters")
        self.confirm_password_field = self.form.get_by_placeholder(
            "Repeat your password"
        )
        # The submit button is the only button inside the form.
        self.create_account_button = self.form.get_by_role("button")
        self.sign_in_link = page.get_by_role("button", name="Sign in", exact=True)

    def open_from_header(self) -> None:
        self.click(self.header_register_button)
        self.wait_until_visible(self.heading)

    def open_from_sign_in(self) -> None:
        self.click(self.create_one_button)
        self.wait_until_visible(self.heading)

    def create_account(
        self,
        full_name: str,
        email: str,
        password: str,
        confirm_password: str,
    ) -> None:
        self.fill(self.full_name_field, full_name)
        self.fill(self.email_field, email)
        self.fill(self.password_field, password)
        self.fill(self.confirm_password_field, confirm_password)
        self.click(self.create_account_button)


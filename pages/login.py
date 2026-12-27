from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for signing in to the trip planner."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.form = page.locator("form").filter(
            has=page.get_by_role("button", name="Sign In", exact=True)
        )
        self.email_field = self.form.locator('input[type="email"]')
        self.password_field = self.form.locator('input[type="password"]')
        self.sign_in_button = self.page.get_by_role(
            "button", name="Sign In", exact=True
        )
        self.create_one_button = self.page.get_by_role(
            "button", name="Create one", exact=True
        )

    def click_create_one(self) -> None:
        self.click(self.create_one_button)

    def login(self, email: str, password: str) -> None:
        self.fill(self.email_field, email)
        self.fill(self.password_field, password)
        self.click(self.sign_in_button)

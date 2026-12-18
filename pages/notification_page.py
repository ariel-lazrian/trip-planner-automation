from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class NotificationPage(BasePage):
    """Page object for application-wide toast notifications."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.notification: Locator = page.locator("#toast-container .toast").last
        self.notification_text: Locator = self.notification.locator("span").nth(1)

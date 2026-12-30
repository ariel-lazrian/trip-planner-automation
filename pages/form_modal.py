from playwright.sync_api import Page

from pages.base_page import BasePage


class FormModal(BasePage):
    """Shared popup form used for days, activities, the budget and expenses."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.form_modal = page.locator("#form-modal")
        self.form_error = self.form_modal.locator("#modal-form-error")
        self.submit_button = self.form_modal.locator('button[type="submit"]')
        self.cancel_button = self.form_modal.locator("#modal-cancel")
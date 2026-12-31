from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage
from pages.form_modal import FormModal


class JournalCard:
    def __init__(self, root: Locator):
        self.root = root
        self.date = root.get_by_test_id("journal-entry-date")
        self.title = root.get_by_test_id("journal-entry-title")
        self.preview = root.get_by_test_id("journal-entry-preview")
        self.edit_button = root.get_by_test_id("edit-journal-entry")
        self.delete_button = root.get_by_test_id("delete-journal-entry")


class JournalPage(BasePage):
    """Page object for the Travel Journal section on a trip details page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.section = page.get_by_test_id("journal-section")
        self.journal_list = page.get_by_test_id("journal-list")
        self.journals = page.get_by_test_id("journal-entry-card")
        self.add_journal_button = page.get_by_test_id("add-journal-entry")

        self.form = FormModal(page)
        self.title_field = self.form.form_modal.locator("#modal-field-title")
        self.date_field = self.form.form_modal.locator("#modal-field-date")
        self.content_field = self.form.form_modal.locator("#modal-field-content")

        self.confirmation_dialog = page.locator("#confirm-modal")
        self.confirm_delete_button = self.confirmation_dialog.get_by_role(
            "button", name="Delete Entry", exact=True
        )
        self.cancel_delete_button = self.confirmation_dialog.get_by_role(
            "button", name="Cancel", exact=True
        )

    def journal_card(self, title: str) -> JournalCard:
        return JournalCard(self.filter(self.journals, title))

    def fill_journal_form(self, title: str, date: str, content: str) -> None:
        self.fill(self.title_field, title)
        self.fill(self.date_field, date)
        self.fill(self.content_field, content)

    def add_journal(self, title: str, date: str, content: str) -> None:
        self.click(self.add_journal_button)
        self.fill_journal_form(title, date, content)
        self.click(self.form.submit_button)

    def edit_journal(
        self,
        current_title: str,
        title: str,
        date: str,
        content: str,
    ) -> None:
        self.click(self.journal_card(current_title).edit_button)
        expect(self.title_field).to_have_value(current_title)
        self.fill_journal_form(title, date, content)
        self.click(self.form.submit_button)

    def cancel_add_journal(self, title: str, date: str, content: str) -> None:
        self.click(self.add_journal_button)
        self.fill_journal_form(title, date, content)
        self.click(self.form.cancel_button)

    def cancel_edit_journal(
        self,
        current_title: str,
        title: str,
        date: str,
        content: str,
    ) -> None:
        self.click(self.journal_card(current_title).edit_button)
        expect(self.title_field).to_have_value(current_title)
        self.fill_journal_form(title, date, content)
        self.click(self.form.cancel_button)

    def delete_journal(self, title: str) -> None:
        self.click(self.journal_card(title).delete_button)
        self.click(self.confirm_delete_button)

    def cancel_journal_deletion(self, title: str) -> None:
        self.click(self.journal_card(title).delete_button)
        self.click(self.cancel_delete_button)

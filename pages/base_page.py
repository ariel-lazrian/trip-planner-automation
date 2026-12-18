from playwright.sync_api import Locator, Page


class BasePage:
    """Shared Playwright actions for page objects."""

    def __init__(self, page: Page):
        self.page = page

    def filter(self, locator: Locator, text: str) -> Locator:
        return locator.filter(has_text=text)

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def count_elements(self, locator: Locator) -> int:
        return locator.count()

    def wait_until_visible(self, locator: Locator) -> None:
        locator.wait_for(state="visible")

    def get_all_inner_texts(self, locator: Locator) -> list[str]:
        return locator.all_inner_texts()

import pytest
from playwright.sync_api import Page, expect, sync_playwright

from pages.all_pages import AllPages
from pages.trip_details_page import TripDetailsPage
from pages.trip_planner_page import TripPlannerPage

BASE_URL = "http://localhost:8000"


@pytest.fixture(scope="class", autouse=True)
def browser_session(request):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()
        page.goto(BASE_URL, wait_until="domcontentloaded")
        request.cls.page = page
        yield page
        page.close()
        context.close()
        browser.close()


@pytest.fixture(autouse=True)
def return_to_main_page(browser_session: Page) -> None:
    TripPlannerPage(browser_session).return_to_main_page()


@pytest.fixture
def trip_planner_page(browser_session: Page) -> TripPlannerPage:
    return TripPlannerPage(browser_session)


@pytest.fixture
def trip_details_page(browser_session: Page) -> TripDetailsPage:
    return TripDetailsPage(browser_session)


@pytest.fixture
def all_pages(browser_session: Page) -> AllPages:
    return AllPages(browser_session)


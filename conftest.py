from typing import Any, Generator
from uuid import uuid4

import pytest
from playwright.sync_api import Page, expect, sync_playwright

from pages.all_pages import AllPages
from pages.trip_details_page import TripDetailsPage
from pages.trip_planner_page import TripPlannerPage
from test_data.activity import API_ACTIVITY_DATA
from test_data.trip_creation import VALID_TRIP_CREATION_DATA
from test_data.trip_day import API_DAY_DATA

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


@pytest.fixture
def api_trip(browser_session: Page) -> Generator[dict[str, Any], None, None]:
    trip_data = {
        **VALID_TRIP_CREATION_DATA,
        "name": f"{VALID_TRIP_CREATION_DATA['name']} {uuid4().hex}",
    }
    api_request = browser_session.context.request
    response = api_request.post(f"{BASE_URL}/api/trips", data=trip_data)
    assert response.status == 201, (
        f"API trip creation failed with {response.status}: {response.text()}"
    )
    trip = response.json()

    yield trip

    cleanup_response = api_request.delete(f"{BASE_URL}/api/trips/{trip['id']}")
    assert cleanup_response.status == 204, (
        f"API trip cleanup failed with {cleanup_response.status}: "
        f"{cleanup_response.text()}"
    )


@pytest.fixture
def api_day(
    browser_session: Page, api_trip: dict[str, Any]
) -> dict[str, Any]:
    api_request = browser_session.context.request
    day_response = api_request.post(
        f"{BASE_URL}/api/trips/{api_trip['id']}/days",
        data=API_DAY_DATA,
    )
    assert day_response.status == 201, (
        f"API trip-day creation failed with {day_response.status}: "
        f"{day_response.text()}"
    )
    return {"trip": api_trip, "day": day_response.json()}


@pytest.fixture
def api_activity(
    browser_session: Page, api_day: dict[str, Any]
) -> dict[str, Any]:
    api_request = browser_session.context.request
    activity_response = api_request.post(
        f"{BASE_URL}/api/trips/{api_day['trip']['id']}"
        f"/days/{api_day['day']['id']}/activities",
        data=API_ACTIVITY_DATA,
    )
    assert activity_response.status == 201, (
        f"API activity creation failed with {activity_response.status}: "
        f"{activity_response.text()}"
    )
    return {**api_day, "activity": activity_response.json()}

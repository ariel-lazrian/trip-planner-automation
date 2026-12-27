from collections.abc import Generator
from typing import Any
from uuid import uuid4

import pytest
from playwright.sync_api import BrowserContext, Page, Playwright

from config import USER_EMAIL, USER_PASSWORD
from pages.all_pages import AllPages
from pages.create_account import CreateAccountPage
from pages.trip_details_page import TripDetailsPage
from pages.login import LoginPage
from pages.trip_planner_page import TripPlannerPage
from test_data.activity import API_ACTIVITY_DATA
from test_data.trip_creation import VALID_TRIP_CREATION_DATA
from test_data.trip_day import API_DAY_DATA

BASE_URL = "http://localhost:8000"


@pytest.fixture(scope="session")
def auth_state(playwright: Playwright) -> dict[str, Any]:
    """Log in once per run through the API and reuse the token."""
    api = playwright.request.new_context(base_url=BASE_URL)
    response = api.post(
        "/api/auth/login",
        data={"email": USER_EMAIL, "password": USER_PASSWORD},
    )
    assert response.ok, f"API login failed with {response.status}: {response.text()}"
    token = response.json()["access_token"]
    api.dispose()
    return {
        "cookies": [],
        "origins": [
            {
                "origin": BASE_URL,
                "localStorage": [{"name": "trip_planner_token", "value": token}],
            }
        ],
    }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    return {**browser_context_args, "viewport": {"width": 1920, "height": 1080}}


@pytest.fixture
def context(new_context, request: pytest.FixtureRequest) -> BrowserContext:
    """A fresh context per test, logged in unless the test is marked guest."""
    if request.node.get_closest_marker("guest"):
        return new_context()
    return new_context(storage_state=request.getfixturevalue("auth_state"))


@pytest.fixture
def page(page: Page) -> Page:
    page.goto(BASE_URL, wait_until="domcontentloaded")
    return page


@pytest.fixture
def trip_planner_page(page: Page) -> TripPlannerPage:
    return TripPlannerPage(page)


@pytest.fixture
def trip_details_page(page: Page) -> TripDetailsPage:
    return TripDetailsPage(page)


@pytest.fixture
def all_pages(page: Page) -> AllPages:
    return AllPages(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def create_account_page(page: Page) -> CreateAccountPage:
    return CreateAccountPage(page)


@pytest.fixture
def registered_user(page: Page) -> dict[str, str]:
    """Register a new account through the API so a test can sign in with it."""
    user = {
        "full_name": "API User",
        "email": f"user-{uuid4().hex}@example.com",
        "password": "Password123!",
        "password_confirmation": "Password123!",
    }
    response = page.context.request.post(
        f"{BASE_URL}/api/auth/register", data=user
    )
    assert response.status == 201, (
        f"API registration failed with {response.status}: {response.text()}"
    )
    return user


@pytest.fixture
def api_headers(page: Page) -> dict[str, str]:
    """The app keeps its token in localStorage, so API calls must send it."""
    token = page.evaluate(
        "() => localStorage.getItem('trip_planner_token')"
    )
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def api_trip(
    page: Page, api_headers: dict[str, str]
) -> Generator[dict[str, Any], None, None]:
    trip_data = {
        **VALID_TRIP_CREATION_DATA,
        "name": f"{VALID_TRIP_CREATION_DATA['name']} {uuid4().hex}",
    }
    api_request = page.context.request
    response = api_request.post(
        f"{BASE_URL}/api/trips", data=trip_data, headers=api_headers
    )
    assert response.status == 201, (
        f"API trip creation failed with {response.status}: {response.text()}"
    )
    trip = response.json()

    yield trip

    cleanup_response = api_request.delete(
        f"{BASE_URL}/api/trips/{trip['id']}", headers=api_headers
    )
    assert cleanup_response.status == 204, (
        f"API trip cleanup failed with {cleanup_response.status}: "
        f"{cleanup_response.text()}"
    )


@pytest.fixture
def api_day(
    page: Page,
    api_headers: dict[str, str],
    api_trip: dict[str, Any],
) -> dict[str, Any]:
    api_request = page.context.request
    day_response = api_request.post(
        f"{BASE_URL}/api/trips/{api_trip['id']}/days",
        data=API_DAY_DATA,
        headers=api_headers,
    )
    assert day_response.status == 201, (
        f"API trip-day creation failed with {day_response.status}: "
        f"{day_response.text()}"
    )
    return {"trip": api_trip, "day": day_response.json()}


@pytest.fixture
def api_activity(
    page: Page,
    api_headers: dict[str, str],
    api_day: dict[str, Any],
) -> dict[str, Any]:
    api_request = page.context.request
    activity_response = api_request.post(
        f"{BASE_URL}/api/trips/{api_day['trip']['id']}"
        f"/days/{api_day['day']['id']}/activities",
        data=API_ACTIVITY_DATA,
        headers=api_headers,
    )
    assert activity_response.status == 201, (
        f"API activity creation failed with {activity_response.status}: "
        f"{activity_response.text()}"
    )
    return {**api_day, "activity": activity_response.json()}

import json
from collections.abc import Generator
from typing import Any
from uuid import uuid4

import pytest
from playwright.sync_api import APIRequestContext, BrowserContext, Page, Playwright

from config import BASE_URL
from pages.all_pages import AllPages
from pages.budget_section import BudgetSection
from pages.create_account import CreateAccountPage
from pages.expenses_section import ExpensesSection
from pages.journal_page import JournalPage
from pages.trip_details_page import TripDetailsPage
from pages.login import LoginPage
from pages.trip_planner_page import TripPlannerPage
from test_data.activity import API_ACTIVITY_DATA
from test_data.expense import API_BUDGET_DATA, API_EXPENSE_DATA
from test_data.trip_creation import VALID_TRIP_CREATION_DATA
from test_data.trip_day import API_DAY_DATA




def register_user(api: APIRequestContext) -> dict[str, str]:
    """Create a new account through the API."""
    user = {
        "full_name": "API User",
        "email": f"user-{uuid4().hex}@example.com",
        "password": "Password123!",
        "password_confirmation": "Password123!",
    }
    response = api.post(f"{BASE_URL}/api/auth/register", data=user)
    assert response.status == 201, (
        f"API registration failed with {response.status}: {response.text()}"
    )
    return user


@pytest.fixture
def auth_state(playwright: Playwright) -> dict[str, Any]:
    """Every logged-in test gets its own new account."""
    api = playwright.request.new_context()
    user = register_user(api)
    response = api.post(
        f"{BASE_URL}/api/auth/login",
        data={"email": user["email"], "password": user["password"]},
    )
    assert response.ok, f"API login failed with {response.status}: {response.text()}"
    body = response.json()
    api.dispose()
    # the app needs both: the token to call the API, the user to show the header
    return {
        "cookies": [],
        "origins": [
            {
                "origin": BASE_URL,
                "localStorage": [
                    {"name": "trip_planner_token", "value": body["access_token"]},
                    {"name": "trip_planner_user", "value": json.dumps(body["user"])},
                ],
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
    return register_user(page.context.request)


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
    # 404 means the test already removed the trip, for example by resetting the data
    assert cleanup_response.status in (204, 404), (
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
    return day_response.json()


@pytest.fixture
def api_activity(
    page: Page,
    api_headers: dict[str, str],
    api_trip: dict[str, Any],
    api_day: dict[str, Any],
) -> dict[str, Any]:
    api_request = page.context.request
    activity_response = api_request.post(
        f"{BASE_URL}/api/trips/{api_trip['id']}"
        f"/days/{api_day['id']}/activities",
        data=API_ACTIVITY_DATA,
        headers=api_headers,
    )
    assert activity_response.status == 201, (
        f"API activity creation failed with {activity_response.status}: "
        f"{activity_response.text()}"
    )
    return activity_response.json()


@pytest.fixture
def budget_section(page: Page) -> BudgetSection:
    return BudgetSection(page)


@pytest.fixture
def expenses_section(page: Page) -> ExpensesSection:
    return ExpensesSection(page)


@pytest.fixture
def journal_page(page: Page) -> JournalPage:
    return JournalPage(page)


@pytest.fixture
def api_journal(
    page: Page,
    api_headers: dict[str, str],
    api_trip: dict[str, Any],
) -> dict[str, Any]:
    journal_data = {
        "title": "Journal from API",
        "date": "2027-06-11",
        "content": "Journal entry created through the API. "
        + "More travel details from this journal. " * 10,
    }
    response = page.context.request.post(
        f"{BASE_URL}/api/trips/{api_trip['id']}/journal",
        data=journal_data,
        headers=api_headers,
    )
    assert response.status == 201, (
        f"API journal creation failed with {response.status}: {response.text()}"
    )
    return response.json()


@pytest.fixture
def api_budget(
    page: Page,
    api_headers: dict[str, str],
    api_trip: dict[str, Any],
) -> dict[str, Any]:
    """Set the budget of the trip. Every trip already has one, so it is updated."""
    response = page.context.request.put(
        f"{BASE_URL}/api/trips/{api_trip['id']}/budget",
        data=API_BUDGET_DATA,
        headers=api_headers,
    )
    assert response.status == 200, (
        f"API budget update failed with {response.status}: {response.text()}"
    )
    return response.json()


@pytest.fixture
def api_expense(
    page: Page,
    api_headers: dict[str, str],
    api_trip: dict[str, Any],
) -> dict[str, Any]:
    response = page.context.request.post(
        f"{BASE_URL}/api/trips/{api_trip['id']}/expenses",
        data=API_EXPENSE_DATA,
        headers=api_headers,
    )
    assert response.status == 201, (
        f"API expense creation failed with {response.status}: {response.text()}"
    )
    return response.json()

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Playwright + pytest (Python, sync API) UI tests for the Trip Planner web app, reported through Allure. The app is not in this repo: it must already be running at `http://localhost:8000`.

## Commands

The shell is Windows PowerShell, and the virtualenv is `venv/`.

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt; playwright install chromium

pytest                                               # whole suite
pytest tests/test_day_and_activity.py                # one file
pytest "tests/test_day_and_activity.py::TestEditDay::test_edit_day_created_via_api"
pytest -k expense                                    # by name
pytest -o addopts="" --browser chromium              # headless, no slowmo, no Allure output

allure serve reports/allure-results                  # view the report
```

`pytest.ini` runs everything headed with `--slowmo=500`. No linter or formatter is configured.

## Architecture

### Fixtures (`conftest.py`)

All setup, teardown and page-object construction is in `conftest.py`, not in test files.

- **Auth is per test.** The `context` override registers a new account through the API, logs in, and injects `trip_planner_token` and `trip_planner_user` into localStorage. There is no UI login and no shared state between tests. Mark a test `@pytest.mark.guest` to start logged out (registration and login tests).
- The `page` override has already navigated to the base URL before the test body runs.
- **API data fixtures** chain as `api_trip` → `api_day` → `api_activity`, plus `api_expense` on `api_trip`. They create data after the page has loaded, so a test must call `page.reload(wait_until="domcontentloaded")` before looking for it in the UI. Only `api_trip` has teardown; deleting the trip removes what hangs off it.
- API calls need the bearer token from the `api_headers` fixture, because cookies do not authenticate them.

The base URL used by the tests is `BASE_URL` in `conftest.py`. `config.py` reads `.env` but nothing imports it.

### Page objects (`pages/`)

Every page object extends `BasePage`. They expose locators as attributes and hold methods for multi-step flows; assertions (`expect`) stay in the tests. Do not add a method for each single click or fill. An `expect` inside a page object is only for synchronising a flow, as in `ExpensesSection.edit_expense`, where the dialog fills in saved values after it opens.

- Forms are composed, not inherited: `TripForm` (the create/edit trip view, including the calendar picker) is used by `TripPlannerPage` and `TripDetailsPage`; `FormModal` (the `#form-modal` popup) is used by `BudgetSection` and `ExpensesSection`. `TripDetailsPage` defines its own `#form-modal` locators for days and activities.
- `AllPages` bundles the login, trips list, trip details and notification pages. `BudgetSection`, `ExpensesSection` and `CreateAccountPage` are separate fixtures.
- Card-level buttons are located inside one card or row, e.g. `trip_card(name).locator(...)`, since the same test ids repeat in every card.

### Data and expected text

- Inputs live in `test_data/` as dicts that are unpacked straight into page methods (`add_day(**UI_DAY_DATA)`), so their keys must match the parameter names.
- App-facing strings live in `messages.py` as a `StrEnum` key plus a dict mapping it to the text. Add new strings there rather than inline in tests.
- `utils/helpers.py` converts ISO dates to the formats the UI displays.
- Trip dates in `test_data/` are hardcoded, and the app rejects start dates in the past, so they need moving forward as time passes.
- A toast disappears after a few seconds, so assert on the notification before slower checks.

## Reference material (`context/`)

- `Trip_Planner_Functional_STD.md`: the manual test cases (`TC-FUN-*`) that the automated tests come from.
- `Trip-planner/web/`: crawled accessibility trees of each screen and dialog. Use them to choose locators; `duplicateCount` marks elements that need scoping.
- `API-Context/OpenApi,json` (the comma is part of the filename): the app's API spec.

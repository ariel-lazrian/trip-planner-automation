from playwright.sync_api import Page

from pages.login import LoginPage
from pages.journal_page import JournalPage
from pages.notification_page import NotificationPage
from pages.trip_details_page import TripDetailsPage
from pages.trip_planner_page import TripPlannerPage


class AllPages:
    """Facade that provides access to all application page objects."""

    def __init__(self, page: Page):
        self.login_page: LoginPage = LoginPage(page)
        self.trip_planner_page: TripPlannerPage = TripPlannerPage(page)
        self.trip_details_page: TripDetailsPage = TripDetailsPage(page)
        self.journal_page: JournalPage = JournalPage(page)
        self.notification_page: NotificationPage = NotificationPage(page)

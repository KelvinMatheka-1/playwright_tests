import re
from playwright.sync_api import Page, expect

BASE_URL = "https://uda.ke/"


class BasePage:
    """Base class for all Page Objects in the application."""

    def __init__(self, page: Page):
        self.page = page

    def navigate_home(self):
        """Navigate to the main base application URL."""
        self.page.goto(BASE_URL)

    def verify_url_contains(self, pattern: str):
        """Verify that the current URL matches the specified regex pattern."""
        expect(self.page).to_have_url(re.compile(pattern))

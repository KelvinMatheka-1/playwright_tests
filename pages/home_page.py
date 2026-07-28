import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object for UDA Home Page navigation and footer elements."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.register_here_link = page.get_by_role("link", name="Register Here", exact=True)
        self.navigation_heading = page.get_by_role("heading", name="Navigation")
        self.contact_heading = page.get_by_role("heading", name="Contact")
        self.contact_us_link = page.get_by_role("link", name="Contact Us")

    def click_nav_link(self, link_name: str):
        """Click top navigation bar link matching the given name."""
        self.page.get_by_role("link", name=link_name).first.click()

    def verify_page_heading(self, expected_heading: str):
        """Verify main section heading visibility."""
        expect(self.page.get_by_role("heading", name=expected_heading)).to_be_visible()

    def verify_footer_elements(self):
        """Verify visibility of primary footer sections and links."""
        expect(self.navigation_heading).to_be_visible()
        expect(self.contact_heading).to_be_visible()
        expect(self.contact_us_link).to_be_visible()

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Page Object for UDA Membership Registration Form."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.register_here_link = page.get_by_role("link", name="Register Here", exact=True)
        self.personal_details_section = page.get_by_role("paragraph").filter(has_text="Personal Details")
        self.done_modal_button = page.get_by_role("button", name="Done")
        
        self.id_input = page.get_by_role("textbox", name="ID/Passport No")
        self.name_input = page.get_by_role("textbox", name="e.g. Samoei")
        self.phone_input = page.get_by_role("textbox", name="07XXXXXXXX")
        self.email_input = page.get_by_role("textbox", name="example@email.com")

        self.disability_dropdown = page.locator("#rc_select_1")
        self.option_no = page.get_by_text("No", exact=True)
        self.consent_checkbox = page.get_by_role("checkbox", name="I agree to receive periodic")
        self.next_button = page.get_by_role("button", name="Next")

    def open_registration_form(self):
        """Navigate to registration modal from homepage and dismiss modal."""
        self.navigate_home()
        self.register_here_link.click()
        expect(self.personal_details_section).to_be_visible()
        self.done_modal_button.click()

    def fill_registration_details(self, id_number: str, name: str, phone: str, email: str):
        """Fill all standard user personal details into form textboxes."""
        self.id_input.fill(id_number)
        self.name_input.fill(name)
        self.phone_input.fill(phone)
        self.email_input.fill(email)

    def select_disability_option(self, option_text: str = "No"):
        """Interact with custom rc-select dropdown and choose specified option."""
        self.disability_dropdown.click()
        self.option_no.nth(1).click()

    def accept_consent_and_proceed(self):
        """Check user consent checkbox and click next button."""
        self.consent_checkbox.check()
        self.next_button.click()

    def verify_registration_step_two(self):
        """Verify that user has successfully proceeded to step two (Grassroots Election)."""
        expect(self.page.get_by_role("heading", name="Grassroots Election").first).to_be_visible()

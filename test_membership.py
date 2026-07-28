import re
import pytest
from conftest import RegistrationData
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage


@pytest.mark.smoke
def test_membership_page_load(home_page: HomePage):
    """Verify that the base homepage loads and URL matches domain target."""
    home_page.navigate_home()
    home_page.verify_url_contains(r"uda\.ke")


@pytest.mark.regression
def test_uda_registration_flow(registration_page: RegistrationPage, registration_data: RegistrationData):
    """Test full user registration submission flow using valid environment credentials."""
    registration_page.open_registration_form()
    registration_page.fill_registration_details(
        id_number=registration_data.id_number,
        name=registration_data.name,
        phone=registration_data.phone,
        email=registration_data.email,
    )
    registration_page.select_disability_option("No")
    registration_page.accept_consent_and_proceed()
    registration_page.verify_registration_step_two()


@pytest.mark.parametrize(
    "link_name, expected_url, expected_heading",
    [
        ("About Us", "about", "About Us"),
        ("Events", "events", "Events"),
        ("News", "news", "News"),
        ("Resource Center", "downloads", "Downloads"),
    ],
)
@pytest.mark.regression
def test_navbar_navigation(home_page: HomePage, link_name: str, expected_url: str, expected_heading: str):
    """Parametrized test for top navbar link navigation and section rendering."""
    home_page.navigate_home()
    home_page.click_nav_link(link_name)
    home_page.verify_url_contains(expected_url)
    home_page.verify_page_heading(expected_heading)


@pytest.mark.smoke
def test_footer_sections(home_page: HomePage):
    """Verify visibility of footer navigation headings and essential links."""
    home_page.navigate_home()
    home_page.verify_footer_elements()
import pytest
from playwright.sync_api import Page, expect
import re
import os
from dotenv import load_dotenv


load_dotenv()
BASE_URL = "https://uda.ke/"


def test_membership(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_url(BASE_URL)

# Retrieve secure test data from the environment
def test_uda_registration(page: Page):
    test_id_number = os.getenv("TEST_ID_NUMBER")
    test_phone = os.getenv("TEST_PHONE")
    test_name = os.getenv("TEST_NAME")
    test_email = os.getenv("TEST_EMAIL")

    page.goto(BASE_URL)

    # Navigate to the registration page and wait for the form section to render
    page.get_by_role("link", name="Register Here", exact=True).click()
    expect (page.get_by_role("paragraph").filter (has_text="Personal Details")).to_be_visible()

    # Dismiss the initial instructions modal
    page.get_by_role("button", name="Done").click()

    # Fill standard text inputs
    page.get_by_role("textbox", name="ID/Passport No").fill(test_id_number)
    page.get_by_role("textbox", name="e.g. Samoei").fill(test_name)
    page.get_by_role("textbox", name="07XXXXXXXX").fill(test_phone)
    page.get_by_role("textbox", name="example@email.com").fill(test_email)
   
    # Handle the custom React dropdown (rc-select)
    page.locator("#rc_select_1").click()
    # Use exact=True to strictly match 'No', and .nth(1) to target the active dropdown in the DOM
    page.get_by_text("No", exact=True).nth(1).click()
    
    page.get_by_role("checkbox", name="I agree to receive periodic").click()
    page.get_by_role("button", name="Next").click()
    expect(page.get_by_role("heading", name="Grassroots Election").first).to_be_visible()
    

# Parametrize runs this single function multiple times with different data sets
@pytest.mark.parametrize("link_name, expected_url, expected_heading", [
    ("About Us", "about", "About Us"),
    ("Events", "events", "Events"),
    ("News", "news", "News"),
    ("Resource Center", "downloads", "Downloads"),
])

def test_navbar(page: Page, link_name, expected_url, expected_heading):
    page.goto(BASE_URL)

    # page.get_by_role("link", name="About Us").first.click()
    # expect(page).to_have_url(re.compile("about"))
    # expect(page.get_by_role("heading", name="About Us")).to_be_visible()
    
    # page.pause()
    # Use .first to ensure we click the top navbar link, bypassing any duplicate footer links
    page.get_by_role("link", name=link_name).first.click()
    expect(page).to_have_url(re.compile(expected_url))
    expect(page.get_by_role("heading", name=expected_heading)).to_be_visible()
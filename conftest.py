import os
from dataclasses import dataclass
import pytest
from dotenv import load_dotenv
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage

load_dotenv()


@dataclass
class RegistrationData:
    id_number: str
    name: str
    phone: str
    email: str


@pytest.fixture(scope="session")
def registration_data() -> RegistrationData:
    id_number = os.getenv("TEST_ID_NUMBER")
    phone = os.getenv("TEST_PHONE")
    name = os.getenv("TEST_NAME")
    email = os.getenv("TEST_EMAIL")

    missing = []
    if not id_number: missing.append("TEST_ID_NUMBER")
    if not phone: missing.append("TEST_PHONE")
    if not name: missing.append("TEST_NAME")
    if not email: missing.append("TEST_EMAIL")

    if missing:
        pytest.fail(f"Missing required environment variables in .env: {', '.join(missing)}")

    return RegistrationData(
        id_number=id_number,
        phone=phone,
        name=name,
        email=email,
    )


@pytest.fixture
def home_page(page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def registration_page(page) -> RegistrationPage:
    return RegistrationPage(page)

import re

import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


def login(page: Page, username: str, password: str):
    page.goto(URL)
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()


def test_valid_login(page: Page):
    login(page, "standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile(r"inventory\.html"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")


def test_invalid_login(page: Page):
    login(page, "standard_user", "wrong_password")

    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Username and password do not match"
    )
    expect(page).to_have_url(URL)


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_empty_credentials(page: Page, username, password, message):
    login(page, username, password)

    expect(page.locator('[data-test="error"]')).to_contain_text(message)

from playwright.sync_api import Page, expect


def test_products_are_visible(page: Page):
    # Logs in on its own, so it does not depend on another test
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    expect(page.locator('[data-test="inventory-list"]')).to_be_visible()
    expect(page.locator('[data-test="inventory-item"]').first).to_be_visible()

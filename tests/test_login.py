from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from config import LOGIN_ID, PASSWORD


def test_user_can_log_in_with_valid_credentials(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login(LOGIN_ID, PASSWORD)

    expect(login_page.logout_link).to_be_visible()
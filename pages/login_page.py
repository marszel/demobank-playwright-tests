from playwright.sync_api import Page
from config import BASE_URL


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_id = page.locator("#login_id")
        self.password = page.locator("#login_password")
        self.logout_link = page.get_by_role("link", name="Wyloguj")

    def open(self) -> None:
        self.page.goto(BASE_URL)

    def login(self, login_id: str, password: str) -> None:
        self.login_id.fill(login_id)
        self.login_id.press("Enter")
        self.password.fill(password)
        self.password.press("Enter")
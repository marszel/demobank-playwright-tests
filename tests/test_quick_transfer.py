from playwright.sync_api import Page, expect
from config import LOGIN_ID, PASSWORD
from pages.login_page import LoginPage
from pages.quick_transfer_page import QuickTransferPage


def test_user_can_make_quick_transfer(page: Page):
    quick_transfer_page = QuickTransferPage(page)
    login_page = LoginPage(page)
    expected_receiver = "Jan Demobankowy"
    receiver = "1"
    amount = "250,00"
    title = "TestTransfer"

    login_page.open()
    login_page.login(LOGIN_ID, PASSWORD)
    quick_transfer_page.open()
    quick_transfer_page.make_transfer(receiver, amount, title)

    confirmation = quick_transfer_page.confirmation(f"Przelew wykonany! {expected_receiver} - {amount}PLN - {title}")
    expect(confirmation).to_be_visible()


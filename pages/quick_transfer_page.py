from playwright.sync_api import Page, Locator


class QuickTransferPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.quick_transfer_link = page.get_by_role("link", name="szybki przelew")
        self.receiver = page.locator("#widget_1_transfer_receiver")
        self.amount = page.locator("#widget_1_transfer_amount")
        self.title = page.locator("#widget_1_transfer_title")
        self.execute_button = page.get_by_role("button", name="wykonaj", exact=True)

    def open(self) -> None:
        self.quick_transfer_link.click()

    # receiver "" - wybierz odbiorcę przelewu, "1" - Jan Demobankowy, "2" - Chuck Demobankowy
    def make_transfer(self, receiver: str, amount: str, title: str) -> None:
        self.receiver.select_option(receiver)
        self.amount.fill(amount)
        self.title.fill(title)
        self.execute_button.click()

    def confirmation(self, text: str) -> Locator:
        return self.page.get_by_role("link", name=text)

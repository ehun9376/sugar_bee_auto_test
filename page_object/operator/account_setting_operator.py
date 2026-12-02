from page_object.core_page.base_operator import BaseOperator
from page_object.locator.account_setting_locator import AccountSettingLocator
from page_object.locator.common_locator import StorageKey


class AccountSettingOperator(BaseOperator):
    def click_font_size(self, label: str) -> None:
        self.driver.click(AccountSettingLocator.font_size_button(label))

    def click_language(self, label: str) -> None:
        self.driver.click(AccountSettingLocator.language_button(label))

    def is_font_size_selected(self, label: str) -> bool:
        return self.driver.is_visible(AccountSettingLocator.font_size_selected(label))

    def is_page_title_visible(self, title: str) -> bool:
        return self.driver.is_visible(AccountSettingLocator.page_title(title), timeout=20_000)

    def get_stored_font_size(self) -> str | None:
        return self.driver.get_local_storage(StorageKey.FONT_SIZE)

    def click_email_notification_switch(self) -> None:
        self.driver.click(AccountSettingLocator.email_notification_switch())

    def is_email_notification_switch_visible(self) -> bool:
        return self.driver.is_visible(AccountSettingLocator.email_notification_switch(), timeout=20_000)

    def is_email_notification_on(self) -> bool:
        return self.driver.is_visible(AccountSettingLocator.email_notification_switch(True), timeout=3_000)

    def is_email_notification_showing(self, on: bool) -> bool:
        return self.driver.is_visible(AccountSettingLocator.email_notification_switch(on))

from page_object.core_page.base_operator import BaseOperator
from page_object.locator.common_locator import StorageKey
from page_object.locator.notification_prompt_locator import NotificationPromptLocator


class NotificationPromptOperator(BaseOperator):
    def click_enable(self) -> None:
        self.driver.click(NotificationPromptLocator.ENABLE_BUTTON)

    def click_later(self) -> None:
        self.driver.click(NotificationPromptLocator.LATER_BUTTON)

    def is_prompt_visible(self, timeout: int | None = 20_000) -> bool:
        return self.driver.is_visible(NotificationPromptLocator.TITLE, timeout=timeout)

    def is_prompt_hidden(self) -> bool:
        return self.driver.is_hidden(NotificationPromptLocator.TITLE)

    def is_enable_button_visible(self) -> bool:
        return self.driver.is_visible(NotificationPromptLocator.ENABLE_BUTTON)

    def is_later_button_visible(self) -> bool:
        return self.driver.is_visible(NotificationPromptLocator.LATER_BUTTON)

    def is_site_setting_guide_visible(self) -> bool:
        return self.driver.is_visible(NotificationPromptLocator.SITE_SETTING_GUIDE_TITLE)

    def get_dismissed_until(self) -> int | None:
        value = self.driver.get_local_storage(StorageKey.NOTIF_PROMPT_DISMISSED_UNTIL)
        return int(value) if value else None

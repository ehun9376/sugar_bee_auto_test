from page_object.core_page.base_operator import BaseOperator
from page_object.locator.notify_locator import NotifyLocator


class NotifyOperator(BaseOperator):
    def is_read_all_button_visible(self) -> bool:
        return self.driver.is_visible(NotifyLocator.READ_ALL_BUTTON, timeout=20_000)

    def is_notification_visible(self, title: str) -> bool:
        return self.driver.is_visible(NotifyLocator.notification(title))

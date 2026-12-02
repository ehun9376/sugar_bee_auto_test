import allure

from page_object.operator.notify_operator import NotifyOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class NotifyService:
    def __init__(self, driver: PlaywrightDriver):
        self.notify = NotifyOperator(driver)

    @allure.step("UI 開啟通知頁，應看到「{expected_title}」")
    def open_notifications_and_verify(self, notify_path: str, expected_title: str) -> None:
        self.notify.open(notify_path)
        assert self.notify.is_read_all_button_visible(), "通知頁沒有「已全部讀取」按鈕"
        assert self.notify.is_notification_visible(expected_title), f"通知頁沒有「{expected_title}」"

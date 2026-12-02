import time

import allure

from page_object.operator.notification_prompt_operator import NotificationPromptOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver

_DAY_MS = 24 * 60 * 60 * 1000
_TOLERANCE_MS = 60 * 60 * 1000


class NotificationPromptService:
    def __init__(self, driver: PlaywrightDriver):
        self.prompt = NotificationPromptOperator(driver)

    @allure.step("UI 首次進入 {member_home_path}，應跳出「開啟即時通知」")
    def show_notification_prompt_and_verify(self, member_home_path: str) -> None:
        self.prompt.open(member_home_path)
        assert self.prompt.is_prompt_visible(), "沒有跳出「開啟即時通知」視窗"
        assert self.prompt.is_enable_button_visible(), "通知視窗沒有「開啟通知」按鈕"
        assert self.prompt.is_later_button_visible(), "通知視窗沒有「稍後再說」按鈕"

    @allure.step("UI 在通知視窗點「稍後再說」，應暫停提示 {dismiss_days} 天")
    def dismiss_notification_prompt_and_verify(self, member_home_path: str, dismiss_days: int) -> int:
        """回傳 notifPromptDismissedUntil（毫秒時間戳）"""
        self.show_notification_prompt_and_verify(member_home_path)
        self.prompt.click_later()
        assert self.prompt.is_prompt_hidden(), "點「稍後再說」後視窗沒有關閉"
        until = self.prompt.get_dismissed_until()
        assert until, "點「稍後再說」後沒有記錄暫停時間"
        expected = int(time.time() * 1000) + dismiss_days * _DAY_MS
        assert abs(until - expected) <= _TOLERANCE_MS, \
            f"暫停時間應約為 {dismiss_days} 天後，實際差 {(until - expected) / _DAY_MS:.2f} 天"
        self.prompt.open(member_home_path)
        assert not self.prompt.is_prompt_visible(timeout=5_000), "按過「稍後再說」重新進入仍跳出通知視窗"
        return until

    @allure.step("UI 在通知視窗點「開啟通知」但瀏覽器拒絕，應顯示「開啟網站設定」教學")
    def enable_notification_when_browser_denies_and_verify(self, member_home_path: str) -> None:
        self.show_notification_prompt_and_verify(member_home_path)
        self.prompt.click_enable()
        assert self.prompt.is_site_setting_guide_visible(), "瀏覽器拒絕通知後沒有顯示「開啟網站設定」教學"

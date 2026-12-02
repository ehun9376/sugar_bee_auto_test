import allure

from page_object.operator.account_setting_operator import AccountSettingOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class AccountSettingService:
    """字級、語言只存在瀏覽器端，每個測試用新的 browser context，不需要還原"""

    def __init__(self, driver: PlaywrightDriver):
        self.setting = AccountSettingOperator(driver)

    @allure.step("UI 在帳號設定把字級改成「{label}」")
    def change_font_size_and_verify(self, account_setting_path: str, label: str, storage_value: str) -> None:
        self.setting.open(account_setting_path)
        self.setting.click_font_size(label)
        assert self.setting.is_font_size_selected(label), f"字級「{label}」沒有變成選取狀態"
        stored = self.setting.get_stored_font_size()
        assert stored == storage_value, f"localStorage 字級應為 {storage_value}，實際為 {stored}"

    @allure.step("UI 在帳號設定把語言切換成「{label}」")
    def change_language_and_verify(self, account_setting_path: str, label: str, expected_title: str) -> None:
        self.setting.open(account_setting_path)
        self.setting.click_language(label)
        assert self.setting.is_page_title_visible(expected_title), f"切換語言後沒有出現「{expected_title}」"

    @allure.step("UI 切換電子郵件通知開關，重新進入頁面後應維持切換後的狀態")
    def toggle_email_notification_and_verify(self, account_setting_path: str) -> bool:
        """回傳切換後的狀態"""
        self.setting.open(account_setting_path)
        assert self.setting.is_email_notification_switch_visible(), "帳號設定沒有電子郵件通知開關"
        new_state = not self.setting.is_email_notification_on()
        self.setting.click_email_notification_switch()
        assert self.setting.is_email_notification_showing(new_state), "點擊後開關沒有切換"
        self.setting.open(account_setting_path)
        assert self.setting.is_email_notification_showing(new_state), "重新進入頁面後開關沒有維持切換後的狀態"
        return new_state

    @allure.step("UI 把字級改成「{label}」後重新整理，設定應保留")
    def change_font_size_and_keep_after_reload_and_verify(self, account_setting_path: str, label: str,
                                                          storage_value: str) -> None:
        self.change_font_size_and_verify(account_setting_path, label, storage_value)
        self.setting.reload()
        assert self.setting.is_font_size_selected(label), f"重新整理後字級「{label}」應維持選取"
        assert self.setting.get_stored_font_size() == storage_value, "重新整理後 localStorage 字級應保留"

    @allure.step("UI 把語言切換為「{label}」後重新整理，語言應保留")
    def change_language_and_keep_after_reload_and_verify(self, account_setting_path: str, label: str,
                                                         expected_title: str) -> None:
        self.change_language_and_verify(account_setting_path, label, expected_title)
        self.setting.reload()
        assert self.setting.is_page_title_visible(expected_title), f"重新整理後應仍顯示「{expected_title}」"

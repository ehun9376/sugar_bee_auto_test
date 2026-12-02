import allure

from page_object.operator.common_operator import CommonOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class ThemeService:
    def __init__(self, driver: PlaywrightDriver):
        self.common = CommonOperator(driver)

    @allure.step("UI 在 {page_path} 切換深色模式")
    def toggle_theme_and_verify(self, page_path: str) -> str:
        """回傳切換後的主題（dark / light）"""
        self.common.open(page_path)
        was_dark = self.common.is_dark_mode()
        self.common.click_theme_toggle()
        assert self.common.wait_dark_mode(not was_dark), "點擊後深色模式沒有切換"
        expected = "light" if was_dark else "dark"
        stored = self.common.get_stored_theme()
        assert stored == expected, f"localStorage 主題應為 {expected}，實際為 {stored}"
        return expected

    @allure.step("UI 在 {page_path} 切換深色模式後重新整理，主題應保留")
    def toggle_theme_and_keep_after_reload_and_verify(self, page_path: str) -> str:
        expected = self.toggle_theme_and_verify(page_path)
        self.common.reload()
        assert self.common.wait_dark_mode(expected == "dark"), f"重新整理後主題應維持 {expected}"
        return expected

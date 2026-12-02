import allure

from page_object.operator.common_operator import CommonOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class FrontendHealthService:
    def __init__(self, driver: PlaywrightDriver):
        self.common = CommonOperator(driver)

    @allure.step("UI 開啟 {path}，不應有 JS 錯誤或 console.error")
    def open_page_without_errors_and_verify(self, path: str) -> list[str]:
        """回傳收集到的錯誤（應為空）"""
        errors = self.common.start_error_capture()
        self.common.open(path)
        self.common.wait_for_page_idle()
        assert not errors, f"{path} 出現前端錯誤：" + " | ".join(e[:200] for e in errors[:5])
        return errors

    @allure.step("UI 開啟 {path}，DOMContentLoaded 應在 {dcl_budget_ms} ms 內、load 在 {load_budget_ms} ms 內")
    def open_page_within_budget_and_verify(self, path: str, dcl_budget_ms: int, load_budget_ms: int) -> dict:
        """回傳載入時間"""
        self.common.open(path)
        timing = self.common.get_navigation_timing()
        assert timing, f"{path} 取不到載入時間"
        assert timing["dom_content_loaded"] <= dcl_budget_ms, \
            f"{path} DOMContentLoaded {timing['dom_content_loaded']:.0f} ms 超過 {dcl_budget_ms} ms"
        assert timing["load"] <= load_budget_ms, f"{path} load {timing['load']:.0f} ms 超過 {load_budget_ms} ms"
        return timing

    @allure.step("UI 以 {width}x{height} 開啟 {path}，不應出現橫向捲軸")
    def open_page_without_horizontal_scroll_and_verify(self, path: str, width: int, height: int) -> dict:
        self.common.set_viewport(width, height)
        self.common.open(path)
        self.common.wait_for_page_idle()
        widths = self.common.get_horizontal_overflow()
        assert widths["scroll_width"] <= widths["client_width"], \
            f"{path} 在 {width}px 寬出現橫向捲軸：內容寬 {widths['scroll_width']} > 畫面寬 {widths['client_width']}"
        return widths

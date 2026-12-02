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

    @allure.step("UI 開啟 {path} 並捲到底，畫面上的圖片都應載入成功")
    def open_page_without_broken_images_and_verify(self, path: str, scroll_steps: int, step_px: int) -> None:
        self.common.open(path)
        self.common.scroll_through_page(scroll_steps, step_px)
        self.common.wait_for_page_idle()
        broken = self.common.get_broken_images()
        assert not broken, f"{path} 有 {len(broken)} 張圖片載入失敗：{broken[:5]}"

    @allure.step("UI 開啟 {path}，沒有名稱的圖示按鈕 / 連結數量應為 {known_unnamed} 個（已知）")
    def open_page_with_named_controls_and_verify(self, path: str, known_unnamed: int) -> list[str]:
        """回傳沒有名稱的控制項（給螢幕閱讀器用的 aria-label 等）"""
        self.common.open(path)
        self.common.wait_for_page_idle()
        unnamed = self.common.get_unnamed_controls()
        assert len(unnamed) <= known_unnamed, \
            f"{path} 出現新的沒有名稱的按鈕 / 連結（{len(unnamed)} 個，已知 {known_unnamed}）：{unnamed[:5]}"
        assert len(unnamed) == known_unnamed, \
            f"{path} 沒有名稱的按鈕 / 連結已減少為 {len(unnamed)} 個，請更新 yaml 的 known_unnamed（原本 {known_unnamed}）"
        return unnamed

    @allure.step("UI 以 {width}x{height} 開啟 {path}，CLS 應 ≤ {max_cls}、LCP 應 ≤ {max_lcp_ms} ms")
    def open_page_within_web_vitals_and_verify(self, path: str, width: int, height: int, max_cls: float,
                                               max_lcp_ms: int) -> dict:
        """回傳 {cls, lcp}"""
        self.common.set_viewport(width, height)
        self.common.observe_web_vitals()
        self.common.open(path)
        self.common.wait_for_page_idle()  # 會員頁的版面跳動常在 API 回來後（載入後 3~4 秒）才發生
        vitals = self.common.get_web_vitals()
        assert vitals, f"{path} 取不到 Web Vitals"
        assert vitals["cls"] <= max_cls, f"{path}（{width}px）版面跳動 CLS {vitals['cls']:.3f} 超過 {max_cls}"
        assert vitals["lcp"] <= max_lcp_ms, f"{path}（{width}px）LCP {vitals['lcp']:.0f} ms 超過 {max_lcp_ms} ms"
        return vitals

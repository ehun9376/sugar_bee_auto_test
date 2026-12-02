import re

import allure

from page_object.operator.common_operator import CommonOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver

_CJK = re.compile(r"[\u4e00-\u9fff]")


class I18nService:
    def __init__(self, driver: PlaywrightDriver):
        self.common = CommonOperator(driver)

    @allure.step("UI 以英文開啟 {path}，介面不應有未翻譯的中文（已知的除外）")
    def open_page_in_english_and_verify(self, path: str, known_untranslated: list[str], allowed: list[str]) -> list[str]:
        """回傳這一頁目前仍未翻譯的介面文字"""
        self.common.open(path)
        self.common.wait_for_page_idle()
        texts = {" ".join(t.split()) for t in self.common.get_ui_texts()}
        untranslated = sorted(t for t in texts if _CJK.search(t) and t not in allowed)
        new = [t for t in untranslated if t not in known_untranslated]
        fixed = [t for t in known_untranslated if t not in untranslated]
        assert not new, f"{path} 出現新的未翻譯文字：{new[:10]}"
        assert not fixed, f"{path} 這些文字已經翻譯好了，請從 yaml 的 known_untranslated 移除：{fixed}"
        return untranslated

"""活動頁（例如 /app/double11）。"""
from page_object.core_page.core_locator import CoreLocator


class EventLocator:
    VIEW_PLAN_BUTTON = CoreLocator("「查看會員方案」", '//main//button[normalize-space()="查看會員方案"]')

    @staticmethod
    def heading(text: str) -> CoreLocator:
        return CoreLocator(f"活動標題「{text}」", f'//main//h1[normalize-space()="{text}"]')

    @staticmethod
    def message(text: str) -> CoreLocator:
        return CoreLocator(f"活動訊息「{text}」", f'//main//p[normalize-space()="{text}"]')

"""/app/notify 通知頁。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class NotifyLocator:
    READ_ALL_BUTTON = CoreLocator("已全部讀取按鈕", '//main//button[normalize-space()="已全部讀取"]')

    @staticmethod
    def notification(title: str) -> CoreLocator:
        return CoreLocator(f"通知「{title}」", f'//main//*[normalize-space()="{title}"]', visible_only=True)

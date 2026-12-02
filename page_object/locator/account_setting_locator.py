"""/app/accountsetting 帳號設定。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：此頁有「刪除帳號」「變更密碼」「即時位置」等，刻意不定義，避免測試誤點。
"""
from page_object.core_page.core_locator import CoreLocator


class AccountSettingLocator:
    @staticmethod
    def font_size_button(label: str) -> CoreLocator:
        return CoreLocator(f"字級「{label}」按鈕", f'//main//button[normalize-space()="{label}"]')

    @staticmethod
    def font_size_selected(label: str) -> CoreLocator:
        return CoreLocator(f"字級「{label}」已選取", f'//main//button[normalize-space()="{label}" and @aria-pressed="true"]')

    @staticmethod
    def language_button(label: str) -> CoreLocator:
        return CoreLocator(f"語言「{label}」按鈕", f'//main//button[normalize-space()="{label}"]')

    @staticmethod
    def page_title(title: str) -> CoreLocator:
        return CoreLocator(f"頁面標題「{title}」", f'//main//p[normalize-space()="{title}"]', visible_only=True)

    @staticmethod
    def email_notification_switch(checked: bool | None = None) -> CoreLocator:
        # ⚠ 相對位置定位（「電子郵件通知」文字所在區塊旁的開關），結構一改就會壞
        xpath = '//main//p[normalize-space()="電子郵件通知"]/../following-sibling::button[@role="switch"]'
        if checked is None:
            return CoreLocator("電子郵件通知開關", xpath)
        state = "true" if checked else "false"
        return CoreLocator(f"電子郵件通知開關為 {state}", f'{xpath}[@aria-checked="{state}"]')

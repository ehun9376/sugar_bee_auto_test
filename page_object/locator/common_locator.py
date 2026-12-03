"""全站共用元件。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class CommonLocator:
    # 側邊選單裡也有一顆（aria-label），平常在畫面外點不到，所以用 header 這顆的 title
    THEME_TOGGLE_BUTTON = CoreLocator("深色模式切換按鈕", '//button[@title="切換深色模式"]', visible_only=True)
    # 錯誤 / 提示用的 MUI 對話框
    ALERT_DIALOG_MESSAGE = CoreLocator("提示對話框訊息", '//div[@role="dialog"]//p[contains(@class,"alert-dialog-content")]', visible_only=True)
    @staticmethod
    def alert_dialog_title(text: str) -> CoreLocator:
        """提示對話框的標題（例如「更新失敗」），和內文（ALERT_DIALOG_MESSAGE）是不同元素"""
        return CoreLocator(f"提示對話框標題「{text}」",
                           f'//div[@role="dialog"]//*[not(*) and normalize-space()="{text}"]', visible_only=True)

    ALERT_DIALOG_CONFIRM_BUTTON = CoreLocator("提示對話框確認按鈕", '//div[@role="dialog"]//button[contains(@class,"alert-dialog-btn")]', visible_only=True)


    # 介面元素（翻譯檢查用）：按鈕、導覽連結、標題、分頁、label
    UI_TEXT_ELEMENTS = CoreLocator(
        "介面文字元素", '//button | //nav//a | //h1 | //h2 | //h3 | //*[@role="tab"] | //label', visible_only=True)


class StorageKey:
    """前端存在 localStorage 的 key"""
    USER_TOKEN = "userToken"
    THEME = "sugarbee-theme"
    FONT_SIZE = "sugarbee-font-size"
    NOTIF_PROMPT_DISMISSED_UNTIL = "notifPromptDismissedUntil"
    ONBOARDING_SEEN = "onboardingSeen"
    DAILY_WHEEL_DISMISSED_DATE = "dailyWheelDismissedDate"
    DAILY_CHAT_GUIDE_SHOWN = "dailyChatGuideShown"
    MEMBER_LANG = "sugarbee-lang"
    DARK_CLASS = "dark"

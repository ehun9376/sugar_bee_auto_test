"""登入後首次進入會員區跳出的「開啟即時通知」視窗（瀏覽器通知權限尚未決定時才會出現）"""
from page_object.core_page.core_locator import CoreLocator

_SCRIM = '//div[contains(@class,"overlay-scrim")]'


class NotificationPromptLocator:
    TITLE = CoreLocator("「開啟即時通知」標題", f'{_SCRIM}//*[normalize-space()="開啟即時通知"]', visible_only=True)
    ENABLE_BUTTON = CoreLocator("「開啟通知」按鈕", f'{_SCRIM}//button[normalize-space()="開啟通知"]', visible_only=True)
    LATER_BUTTON = CoreLocator("「稍後再說」按鈕", f'{_SCRIM}//button[normalize-space()="稍後再說"]', visible_only=True)
    # 瀏覽器拒絕通知權限時，網站改顯示的教學視窗
    SITE_SETTING_GUIDE_TITLE = CoreLocator("「開啟網站設定」教學", f'{_SCRIM}//*[normalize-space()="開啟網站設定"]',
                                           visible_only=True)

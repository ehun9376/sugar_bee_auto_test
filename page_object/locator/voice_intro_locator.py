"""/app/settingvoice 語音自介。
注意：「確認送審」會把錄音送去人工審核（通過後別人聽得到），目前刻意不定義，只測到送出前。
"""
from page_object.core_page.core_locator import CoreLocator


class VoiceIntroLocator:
    # 開始錄音與停止錄音是同一顆按鈕（錄音中文字變成計時）
    RECORD_BUTTON = CoreLocator("「錄製語音自介」按鈕", '//main//button[@aria-label="錄製語音自介"]')
    PLAY_BUTTON = CoreLocator("試聽「播放」", '//main//button[@aria-label="播放"]')
    RERECORD_BUTTON = CoreLocator("「重新錄製」", '//main//button[normalize-space()="重新錄製"]')

    @staticmethod
    def recording_timer_is(text: str) -> CoreLocator:
        return CoreLocator(f"錄音計時 {text}", f'//main//button[@aria-label="錄製語音自介"]//span[normalize-space()="{text}"]')

    @staticmethod
    def preview_duration_is(text: str) -> CoreLocator:
        return CoreLocator(f"試聽長度 {text}", f'//main//*[not(*) and normalize-space()="{text}"]', visible_only=True)

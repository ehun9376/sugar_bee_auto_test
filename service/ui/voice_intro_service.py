import allure

from page_object.operator.voice_intro_operator import VoiceIntroOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class VoiceIntroService:
    def __init__(self, driver: PlaywrightDriver):
        self.voice = VoiceIntroOperator(driver)

    @allure.step("UI 錄製 {seconds} 秒語音自介、試聽後重新錄製（不送審）")
    def record_voice_intro_without_submit_and_verify(self, voice_path: str, seconds: int) -> None:
        timer = f"00:{seconds:02d}"
        self.voice.open(voice_path)
        assert self.voice.is_record_button_visible(), "語音自介頁沒有錄音按鈕"
        self.voice.click_record()
        assert self.voice.is_recording_timer_reached(timer), f"錄音計時沒有走到 {timer}（麥克風可能沒有啟用）"
        self.voice.click_record()
        assert self.voice.is_play_button_visible(), "停止錄音後沒有出現試聽"
        assert self.voice.is_preview_duration_visible(timer), f"試聽長度應顯示 {timer}"
        self.voice.click_rerecord()
        assert self.voice.is_play_button_hidden(), "按「重新錄製」後試聽應消失"
        assert self.voice.is_record_button_visible(), "按「重新錄製」後應回到錄音按鈕"

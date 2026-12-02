from page_object.core_page.base_operator import BaseOperator
from page_object.locator.voice_intro_locator import VoiceIntroLocator as L


class VoiceIntroOperator(BaseOperator):
    """沒有「確認送審」的點擊方法"""

    def click_record(self) -> None:
        self.driver.click(L.RECORD_BUTTON)

    def click_rerecord(self) -> None:
        self.driver.click(L.RERECORD_BUTTON)

    def is_record_button_visible(self) -> bool:
        return self.driver.is_visible(L.RECORD_BUTTON, timeout=20_000)

    def is_recording_timer_reached(self, text: str) -> bool:
        return self.driver.is_visible(L.recording_timer_is(text), timeout=15_000)

    def is_play_button_visible(self) -> bool:
        return self.driver.is_visible(L.PLAY_BUTTON)

    def is_play_button_hidden(self) -> bool:
        return self.driver.is_hidden(L.PLAY_BUTTON)

    def is_preview_duration_visible(self, text: str) -> bool:
        return self.driver.is_visible(L.preview_duration_is(text))

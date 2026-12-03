from page_object.core_page.base_operator import BaseOperator
from page_object.locator.setting_intro_locator import SettingIntroLocator


class SettingIntroOperator(BaseOperator):
    def input_introduction(self, text: str) -> None:
        self.driver.fill(SettingIntroLocator.INTRODUCTION_INPUT, text)

    def click_save(self) -> None:
        self.driver.click(SettingIntroLocator.SAVE_BUTTON)

    def is_introduction_input_visible(self) -> bool:
        return self.driver.is_visible(SettingIntroLocator.INTRODUCTION_INPUT, timeout=20_000)

    def input_nickname(self, text: str) -> None:
        self.driver.fill(SettingIntroLocator.NICKNAME_INPUT, text)

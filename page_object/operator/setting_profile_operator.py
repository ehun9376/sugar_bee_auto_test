from page_object.core_page.base_operator import BaseOperator
from page_object.locator.setting_profile_locator import SettingProfileLocator


class SettingProfileOperator(BaseOperator):
    def input_height(self, height: int) -> None:
        self.driver.fill(SettingProfileLocator.HEIGHT_INPUT, str(height))

    def click_save(self) -> None:
        self.driver.click(SettingProfileLocator.SAVE_BUTTON)

    def is_height_input_visible(self) -> bool:
        return self.driver.is_visible(SettingProfileLocator.HEIGHT_INPUT, timeout=20_000)

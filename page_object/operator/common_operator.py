from page_object.core_page.base_operator import BaseOperator
from page_object.locator.common_locator import CommonLocator, StorageKey


class CommonOperator(BaseOperator):
    def click_theme_toggle(self) -> None:
        self.driver.click(CommonLocator.THEME_TOGGLE_BUTTON)

    def is_dark_mode(self) -> bool:
        return self.driver.has_html_class(StorageKey.DARK_CLASS)

    def wait_dark_mode(self, dark: bool) -> bool:
        return self.driver.wait_html_class(StorageKey.DARK_CLASS, dark)

    def get_stored_theme(self) -> str | None:
        return self.driver.get_local_storage(StorageKey.THEME)

    def get_user_token(self) -> str | None:
        return self.driver.get_local_storage(StorageKey.USER_TOKEN)

    def is_alert_dialog_visible(self) -> bool:
        return self.driver.is_visible(CommonLocator.ALERT_DIALOG_MESSAGE)

    def get_alert_dialog_message(self) -> str:
        return self.driver.get_text(CommonLocator.ALERT_DIALOG_MESSAGE)

    def click_alert_dialog_confirm(self) -> None:
        self.driver.click(CommonLocator.ALERT_DIALOG_CONFIRM_BUTTON)

    def get_stored_value(self, key: str) -> str | None:
        return self.driver.get_local_storage(key)

    def start_error_capture(self) -> list[str]:
        return self.driver.start_error_capture()

    def wait_for_page_idle(self) -> None:
        self.driver.wait_for_idle()

    def get_ui_texts(self) -> list[str]:
        """畫面上介面元素的文字與 aria-label"""
        return (self.driver.get_all_texts(CommonLocator.UI_TEXT_ELEMENTS)
                + self.driver.get_all_attributes(CommonLocator.UI_TEXT_ELEMENTS, "aria-label"))

    def set_viewport(self, width: int, height: int) -> None:
        self.driver.set_viewport(width, height)

    def get_horizontal_overflow(self) -> dict:
        return self.driver.get_horizontal_overflow()

    def scroll_through_page(self, steps: int, step_px: int) -> None:
        """分段往下捲，讓延遲載入的圖片開始載入"""
        for _ in range(steps):
            self.driver.scroll_by(step_px)

    def get_broken_images(self) -> list[str]:
        return self.driver.get_broken_images()

    def get_unnamed_controls(self) -> list[str]:
        return self.driver.get_unnamed_controls()

    def observe_web_vitals(self) -> None:
        self.driver.observe_web_vitals()

    def get_web_vitals(self) -> dict:
        return self.driver.get_web_vitals()

    def is_alert_dialog_title_visible(self, text: str) -> bool:
        return self.driver.is_visible(CommonLocator.alert_dialog_title(text))

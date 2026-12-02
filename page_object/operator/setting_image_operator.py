from page_object.core_page.base_operator import BaseOperator
from page_object.locator.setting_image_locator import SettingImageLocator as L


class SettingImageOperator(BaseOperator):
    def upload_photo_to_slot(self, n: int, file_path: str) -> None:
        self.driver.upload_via_file_chooser(L.slot(n), file_path)

    def click_slot_remove(self, n: int) -> None:
        self.driver.click(L.slot_remove(n))

    def click_confirm_upload(self) -> None:
        self.driver.click(L.CONFIRM_UPLOAD_BUTTON)

    def is_slot_empty(self, n: int) -> bool:
        return self.driver.is_visible(L.slot_empty(n), timeout=20_000)

    def is_slot_image_visible(self, n: int) -> bool:
        return self.driver.is_visible(L.slot_image(n), timeout=20_000)

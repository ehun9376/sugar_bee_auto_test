import allure

from page_object.operator.setting_image_operator import SettingImageOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class SettingImageService:
    def __init__(self, driver: PlaywrightDriver):
        self.image = SettingImageOperator(driver)

    @allure.step("UI 在照片 {slot} 上傳 {file_path} 並確認上傳，應導回個人頁")
    def upload_my_photo_and_verify(self, setting_image_path: str, profile_path: str, slot: int, file_path: str) -> None:
        self.image.open(setting_image_path)
        assert self.image.is_slot_empty(slot), f"照片 {slot} 不是空格，不可覆蓋既有照片"
        self.image.upload_photo_to_slot(slot, file_path)
        assert self.image.is_slot_image_visible(slot), f"選檔後照片 {slot} 沒有顯示預覽"
        self.image.click_confirm_upload()
        assert self.image.is_url_match(f"{profile_path}\\?id=\\d+", timeout=30_000), \
            f"確認上傳後應導回個人頁，目前網址 {self.image.get_current_url()}"

    @allure.step("UI 移除照片 {slot}（只限測試自己上傳的那一格）並儲存，應導回個人頁")
    def delete_my_photo_and_verify(self, setting_image_path: str, profile_path: str, slot: int,
                                   uploaded_slot: int) -> None:
        assert slot == uploaded_slot, f"只能移除測試上傳的照片 {uploaded_slot}，不可移除照片 {slot}"
        self.image.open(setting_image_path)
        assert self.image.is_slot_image_visible(slot), f"照片 {slot} 沒有圖片可移除"
        self.image.click_slot_remove(slot)
        assert self.image.is_slot_empty(slot), f"移除後照片 {slot} 沒有變回空格"
        self.image.click_confirm_upload()
        assert self.image.is_url_match(f"{profile_path}\\?id=\\d+", timeout=30_000), \
            f"儲存後應導回個人頁，目前網址 {self.image.get_current_url()}"

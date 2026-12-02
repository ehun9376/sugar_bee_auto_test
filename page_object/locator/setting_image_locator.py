"""/app/settingimage 個人照片。網站目前沒有 data-testid，先用文字定位。
注意：刪除圖示只允許用在測試自己上傳的那一格（由 Service 把關），不可刪到原有照片。
"""
from page_object.core_page.core_locator import CoreLocator


def _slot(n: int) -> str:
    # ⚠ 相對位置定位（「照片 N」標籤的下一個區塊），結構一改就會壞
    return f'//main//span[normalize-space()="照片 {n}"]/following-sibling::div[1]'


class SettingImageLocator:
    CONFIRM_UPLOAD_BUTTON = CoreLocator("「確認上傳」", '//main//button[normalize-space()="確認上傳"]')

    @staticmethod
    def slot(n: int) -> CoreLocator:
        return CoreLocator(f"照片 {n} 格", _slot(n))

    @staticmethod
    def slot_image(n: int) -> CoreLocator:
        return CoreLocator(f"照片 {n} 的圖片", f"{_slot(n)}//img")

    @staticmethod
    def slot_empty(n: int) -> CoreLocator:
        return CoreLocator(f"照片 {n} 空格", f'{_slot(n)}//p[normalize-space()="新增照片"]')

    @staticmethod
    def slot_remove(n: int) -> CoreLocator:
        # ⚠ 相對位置定位（照片格內第一個區塊是移除圖示，沒有 aria-label）
        return CoreLocator(f"照片 {n} 的移除圖示", f"{_slot(n)}/div[1]")

"""/app/settingprofile 編輯基本資料。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class SettingProfileLocator:
    HEIGHT_INPUT = CoreLocator("身高欄位", '//main//input[@type="number" and @placeholder="cm"]')
    SAVE_BUTTON = CoreLocator("基本資料「儲存」", '//main//button[normalize-space()="儲存"]')

"""/app/settingintro 編輯自我介紹。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class SettingIntroLocator:
    NICKNAME_INPUT = CoreLocator("暱稱欄位", '//main//input[@placeholder="請輸入暱稱"]')
    INTRODUCTION_INPUT = CoreLocator("自我介紹欄位", '//main//*[@placeholder="請輸入自我介紹"]')
    SAVE_BUTTON = CoreLocator("儲存按鈕", '//main//button[normalize-space()="儲存"]')

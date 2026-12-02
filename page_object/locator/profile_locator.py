"""/app/user?id=<自己> 個人頁。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class ProfileLocator:
    NAME_HEADING = CoreLocator("個人頁暱稱", '//main//h1')
    # ⚠ 相對位置定位（「自我介紹」標題後的第一個段落），區塊結構一改就會壞
    INTRODUCTION_TEXT = CoreLocator("個人頁自我介紹", '//main//h2[normalize-space()="自我介紹"]/following::p[1]')

    @staticmethod
    def introduction_is(text: str) -> CoreLocator:
        """自我介紹內容等於 text（用來等畫面更新）"""
        return CoreLocator(f"自我介紹為「{text}」",
                           f'//main//h2[normalize-space()="自我介紹"]/following::p[1][normalize-space()="{text}"]')

    @staticmethod
    def appearance_item(text: str) -> CoreLocator:
        """外型資訊的一行，例如「身高:174 cm」"""
        return CoreLocator(f"外型資訊「{text}」", f'//main//p[normalize-space()="{text}"]')

"""/app/guide 互動指南。網站目前沒有 data-testid，先用文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class GuideLocator:
    VIEW_ALL_LINK = CoreLocator("「看全部」連結", '//main//a[normalize-space()="看全部"]')

    @staticmethod
    def heading(text: str) -> CoreLocator:
        return CoreLocator(f"標題「{text}」", f'//main//h1[normalize-space()="{text}"]')

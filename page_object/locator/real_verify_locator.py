"""/app/realverify 真人認證。需要錄影，只看說明與驗證密語，不定義「開始錄影」。"""
from page_object.core_page.core_locator import CoreLocator


class RealVerifyLocator:
    @staticmethod
    def passphrase(text: str) -> CoreLocator:
        return CoreLocator(f"驗證密語「{text}」",
                           f'//main//p[contains(normalize-space(),"專屬驗證密語")]/span[normalize-space()="{text}"]')

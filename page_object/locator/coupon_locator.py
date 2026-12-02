"""/app/mycoupons 我的折扣券。網站目前沒有 data-testid，先用文字定位。
注意：「預備下次續費」會影響之後自動扣款套用的折扣券，「複製」會寫入剪貼簿，都刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class CouponLocator:
    @staticmethod
    def coupon_code(code: str) -> CoreLocator:
        return CoreLocator(f"折扣碼「{code}」", f'//main//p[normalize-space()="{code}"]')

    @staticmethod
    def campaign_name(name: str) -> CoreLocator:
        return CoreLocator(f"活動名稱「{name}」", f'//main//p[normalize-space()="{name}"]')

    @staticmethod
    def discount_text(text: str) -> CoreLocator:
        return CoreLocator(f"折抵「{text}」", f'//main//p[normalize-space()="{text}"]')

from page_object.core_page.base_operator import BaseOperator
from page_object.locator.coupon_locator import CouponLocator


class CouponOperator(BaseOperator):
    def is_coupon_code_visible(self, code: str) -> bool:
        return self.driver.is_visible(CouponLocator.coupon_code(code), timeout=20_000)

    def is_campaign_name_visible(self, name: str) -> bool:
        return self.driver.is_visible(CouponLocator.campaign_name(name))

    def is_discount_text_visible(self, text: str) -> bool:
        return self.driver.is_visible(CouponLocator.discount_text(text))

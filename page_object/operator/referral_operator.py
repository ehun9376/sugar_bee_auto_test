from page_object.core_page.base_operator import BaseOperator
from page_object.locator.referral_locator import ReferralLocator


class ReferralOperator(BaseOperator):
    def is_referral_code_visible(self) -> bool:
        return self.driver.is_visible(ReferralLocator.REFERRAL_CODE, timeout=20_000)

    def get_referral_code(self) -> str:
        return self.driver.get_text(ReferralLocator.REFERRAL_CODE)

    def get_share_link(self) -> str:
        return self.driver.get_text(ReferralLocator.SHARE_LINK)

    def get_stat_value(self, label: str) -> str:
        return self.driver.get_text(ReferralLocator.stat_value(label))

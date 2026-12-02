from page_object.core_page.base_operator import BaseOperator
from page_object.locator.real_verify_locator import RealVerifyLocator


class RealVerifyOperator(BaseOperator):
    def is_passphrase_visible(self, text: str) -> bool:
        return self.driver.is_visible(RealVerifyLocator.passphrase(text), timeout=20_000)

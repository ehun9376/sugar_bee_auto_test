from page_object.core_page.base_operator import BaseOperator
from page_object.locator.avatar_frame_locator import AvatarFrameLocator


class AvatarFrameOperator(BaseOperator):
    def is_title_visible(self) -> bool:
        return self.driver.is_visible(AvatarFrameLocator.TITLE, timeout=20_000)

    def is_balance_visible(self, amount: int) -> bool:
        return self.driver.is_visible(AvatarFrameLocator.balance(amount))

    def is_frame_in_use(self, name: str) -> bool:
        return self.driver.is_visible(AvatarFrameLocator.frame_in_use(name))

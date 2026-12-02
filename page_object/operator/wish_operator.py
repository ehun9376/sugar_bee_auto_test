from page_object.core_page.base_operator import BaseOperator
from page_object.locator.wish_locator import WishLocator


class WishOperator(BaseOperator):
    def is_wish_article_visible(self) -> bool:
        return self.driver.is_visible(WishLocator.WISH_ARTICLE, timeout=20_000)

    def get_first_wish_content(self) -> str:
        return self.driver.get_text(WishLocator.FIRST_WISH_CONTENT)

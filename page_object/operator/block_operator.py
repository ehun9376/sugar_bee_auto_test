from page_object.core_page.base_operator import BaseOperator
from page_object.locator.block_locator import BlockLocator


class BlockOperator(BaseOperator):
    def is_title_visible(self) -> bool:
        return self.driver.is_visible(BlockLocator.TITLE, timeout=20_000)

    def is_empty_message_visible(self) -> bool:
        return self.driver.is_visible(BlockLocator.EMPTY_MESSAGE)

    def is_empty_message_hidden(self) -> bool:
        return self.driver.is_hidden(BlockLocator.EMPTY_MESSAGE)

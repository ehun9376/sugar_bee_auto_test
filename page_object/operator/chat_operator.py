from page_object.core_page.base_operator import BaseOperator
from page_object.locator.chat_locator import ChatLocator


class ChatOperator(BaseOperator):
    def input_search(self, keyword: str) -> None:
        self.driver.fill(ChatLocator.SEARCH_INPUT, keyword)

    def get_conversation_count_text(self) -> str:
        return self.driver.get_text(ChatLocator.CONVERSATION_COUNT)

    def is_conversation_count_visible(self) -> bool:
        return self.driver.is_visible(ChatLocator.CONVERSATION_COUNT, timeout=20_000)

    def is_search_input_visible(self) -> bool:
        return self.driver.is_visible(ChatLocator.SEARCH_INPUT)

    def is_empty_list_message_visible(self) -> bool:
        return self.driver.is_visible(ChatLocator.EMPTY_LIST_MESSAGE)

    def is_empty_list_message_hidden(self) -> bool:
        return self.driver.is_hidden(ChatLocator.EMPTY_LIST_MESSAGE)

    def is_no_room_selected_visible(self) -> bool:
        return self.driver.is_visible(ChatLocator.NO_ROOM_SELECTED_MESSAGE)

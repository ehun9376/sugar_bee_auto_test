import re

import allure

from page_object.operator.chat_operator import ChatOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class ChatService:
    """只瀏覽聊天列表，不進聊天室、不送訊息"""

    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.nav = MemberNavOperator(driver)
        self.chat = ChatOperator(driver)

    @allure.step("UI 從導覽列「聊天」進入 {chat_path}")
    def open_chat_from_nav_and_verify(self, member_home_path: str, chat_path: str) -> int:
        """回傳畫面顯示的對話數量"""
        self._open_member_home(member_home_path)
        self.nav.click_chat_nav()
        assert self.chat.is_url_match(f"{chat_path}(\\?|$)"), \
            f"沒有進入 {chat_path}，目前網址 {self.chat.get_current_url()}"
        count = self._verify_chat_list_shown()
        assert self.chat.is_no_room_selected_visible(), "未選擇對話時應顯示「選擇一個對話開始聊天」"
        return count

    @allure.step("UI 在聊天列表搜尋不存在的名稱 {keyword}")
    def search_chat_with_no_match_and_verify(self, chat_path: str, keyword: str) -> None:
        self.chat.open(chat_path)
        self._verify_chat_list_shown()
        self.chat.input_search(keyword)
        assert self.chat.is_empty_list_message_visible(), f"搜尋「{keyword}」應顯示沒有聊天紀錄"

    def _verify_chat_list_shown(self) -> int:
        """對話數量與「目前沒有聊天紀錄」提示要一致"""
        assert self.chat.is_conversation_count_visible(), "聊天列表沒有顯示對話數量"
        assert self.chat.is_search_input_visible(), "聊天列表沒有搜尋框"
        text = self.chat.get_conversation_count_text()
        matched = re.fullmatch(r"共 (\d+) 則對話", text)
        assert matched, f"對話數量格式不對：{text}"
        count = int(matched.group(1))
        if count == 0:
            assert self.chat.is_empty_list_message_visible(), "0 則對話時應顯示「目前沒有聊天紀錄」"
        else:
            assert self.chat.is_empty_list_message_hidden(), f"有 {count} 則對話，不應顯示「目前沒有聊天紀錄」"
        return count

    def _open_member_home(self, member_home_path: str) -> None:
        """導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目，所以先等候選人卡片出現"""
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

"""/app/chat 聊天列表。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：只做瀏覽。聊天室項目、「編輯」（刪除對話）、訊息輸入框都刻意不定義，
避免測試誤點進聊天室（會產生已讀、消耗每日開聊天室次數）或送出訊息。
"""
from page_object.core_page.core_locator import CoreLocator


class ChatLocator:
    CONVERSATION_COUNT = CoreLocator(
        "對話數量", '//main//p[starts-with(normalize-space(),"共 ") and contains(normalize-space(),"則對話")]')
    # 桌機版與手機版各有一個搜尋框
    SEARCH_INPUT = CoreLocator("搜尋用戶名稱", '//main//input[@placeholder="搜尋用戶名稱"]', visible_only=True)
    EMPTY_LIST_MESSAGE = CoreLocator("沒有聊天紀錄提示", '//main//p[normalize-space()="目前沒有聊天紀錄"]')
    NO_ROOM_SELECTED_MESSAGE = CoreLocator("尚未選擇對話提示", '//main//p[normalize-space()="選擇一個對話開始聊天"]')

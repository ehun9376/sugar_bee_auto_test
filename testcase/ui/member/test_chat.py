import allure


@allure.feature("Sugarbee UI Test")
@allure.story("聊天")
@allure.title("從導覽列進入聊天列表")
@allure.description("在會員首頁點導覽列「聊天」，確認進入 /app/chat，對話數量與「目前沒有聊天紀錄」提示一致（只瀏覽，不進聊天室、不送訊息）")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_chat_from_nav(chat_service, member_home_path, chat_path):
    chat_service.open_chat_from_nav_and_verify(member_home_path, chat_path)


@allure.feature("Sugarbee UI Test")
@allure.story("聊天")
@allure.title("聊天列表搜尋不存在的名稱")
@allure.description("在聊天列表搜尋框輸入不存在的名稱，確認顯示「目前沒有聊天紀錄」（搜尋只在前端篩選，不會送出任何資料）")
@allure.severity(allure.severity_level.NORMAL)
def test_search_chat_with_no_match(chat_service, chat_path, keyword):
    chat_service.search_chat_with_no_match_and_verify(chat_path, keyword)

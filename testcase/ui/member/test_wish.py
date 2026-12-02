import allure


@allure.feature("Sugarbee UI Test")
@allure.story("許願瓶")
@allure.title("從導覽列進入許願瓶")
@allure.description("前置用 API 取得許願瓶列表；在會員首頁點導覽列「許願瓶」，確認進入 /app/wishes，第一則願望內文和 API 一致（不點「去聊天」）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_wishes_from_nav(wish_service, member_home_path, wish_path, others_wishes):
    wish_service.open_wishes_from_nav_and_verify(member_home_path, wish_path, others_wishes)

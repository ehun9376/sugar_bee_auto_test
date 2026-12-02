import allure


@allure.feature("Sugarbee UI Test")
@allure.story("會員區路由保護")
@allure.title("未登入開啟會員頁會導回登入頁")
@allure.description("沒有 userToken 時直接開啟 /app/* 頁面，確認被導回 /login")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_member_page_without_login(route_guard_service, login_path, member_path):
    route_guard_service.open_member_page_without_login_and_verify(member_path, login_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員區路由保護")
@allure.title("token 無效時被登出並導回登入頁")
@allure.description("localStorage 放入無效 userToken 後開啟會員首頁，API 回 401 時前端應清掉 token 並導回 /login")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_member_page_with_invalid_token(route_guard_service, invalid_token, member_home_path, login_path):
    route_guard_service.open_member_page_with_invalid_token_and_verify(member_home_path, login_path)

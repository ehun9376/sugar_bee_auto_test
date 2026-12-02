import allure


@allure.feature("Sugarbee UI Test")
@allure.story("登入狀態")
@allure.title("API 回認證錯誤時強制登出")
@allure.description("前置在瀏覽器端攔截 /user/me 回 401 或 403（帳號停權）；開啟會員首頁，確認導到登入頁、清除 token、保留主題與字級設定（不影響真實 token）")
@allure.severity(allure.severity_level.CRITICAL)
def test_force_logout_on_auth_error(auth_error_on_user_me, session_service, member_home_path, login_path,
                                    status, body, preserved):
    session_service.open_member_page_with_auth_error_and_verify(member_home_path, login_path, preserved)


@allure.feature("Sugarbee UI Test")
@allure.story("登入狀態")
@allure.title("API 斷線一次自動重試")
@allure.description("前置讓 /user/me 第一次請求斷線；開啟會員首頁，確認前端自動重試、首頁正常載入且維持登入")
@allure.severity(allure.severity_level.NORMAL)
def test_recover_from_network_glitch(network_glitch_on_user_me, session_service, member_home_path, fail_times):
    session_service.open_member_page_with_network_glitch_and_verify(member_home_path)

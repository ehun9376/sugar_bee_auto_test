import allure


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("登入頁顯示 Email / LINE / Google 三種登入方式")
@allure.description("未登入開啟 /login，確認標題、帳密欄位、登入按鈕及第三方登入按鈕都有出現")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_login_page(login_service, login_path):
    login_service.open_login_page_and_verify(login_path)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("從登入頁點「立即註冊」前往註冊頁")
@allure.description("在登入頁點擊「立即註冊」連結，確認導到 /register")
@allure.severity(allure.severity_level.NORMAL)
def test_go_to_register_from_login(login_service, login_path, register_path):
    login_service.go_to_register_from_login_and_verify(login_path, register_path)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("以 Email 登入成功")
@allure.description("用測試帳號在登入頁以 Email 登入，確認進入會員首頁且 localStorage 寫入 userToken")
@allure.severity(allure.severity_level.BLOCKER)
def test_login_with_email(account_login_lock, login_service, login_path, member_home_path, member_account):
    login_service.login_with_email_and_verify(login_path, member_home_path, member_account)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("錯誤帳密登入失敗")
@allure.description("以錯誤帳密登入，確認跳出提示對話框且訊息正確、停留在登入頁且沒有寫入 userToken")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_with_invalid_account(login_service, login_path, email, password, expected_message):
    login_service.login_with_invalid_account_and_verify(login_path, email, password, expected_message)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("第三方登入跳轉")
@allure.description("在登入頁點 LINE / Google 登入，確認跳轉到第三方的登入頁（不實際登入）")
@allure.severity(allure.severity_level.NORMAL)
def test_login_with_third_party_redirect(login_service, login_path, provider, expected_url):
    login_service.login_with_third_party_redirect_and_verify(login_path, provider, expected_url)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("忘記密碼輸入格式錯誤的信箱")
@allure.description("從登入頁點「忘記密碼?」進入 /password，輸入格式錯誤的信箱後送出，確認跳出提示（不會寄出重設密碼信）")
@allure.severity(allure.severity_level.MINOR)
def test_request_password_reset_with_invalid_email(login_service, login_path, forgot_password_path, email,
                                                   expected_message):
    login_service.request_password_reset_with_invalid_email_and_verify(login_path, forgot_password_path, email,
                                                                      expected_message)


@allure.feature("Sugarbee UI Test")
@allure.story("登入")
@allure.title("登入後回到原本要去的會員頁")
@allure.description("未登入開啟會員頁被導到登入頁，用 UI 登入後應回到原本的頁面（已知問題：目前一律回首頁，標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_login_after_deep_link(account_login_lock, login_service, login_path, member_account, member_path):
    login_service.login_after_deep_link_and_verify(member_path, login_path, member_account)



@allure.feature("Sugarbee UI Test")
@allure.story("無障礙")
@allure.title("登入表單可用鍵盤操作")
@allure.description("在登入頁只用 Tab 鍵移動，確認焦點依序到 信箱 → 密碼 → 忘記密碼 → 登入")
@allure.severity(allure.severity_level.NORMAL)
def test_navigate_login_form_by_keyboard(login_service, login_path):
    login_service.navigate_login_form_by_keyboard_and_verify(login_path)


@allure.feature("Sugarbee UI Test")
@allure.story("無障礙")
@allure.title("在密碼欄按 Enter 送出登入")
@allure.description("輸入錯誤帳密後在密碼欄按 Enter，應送出登入並跳出提示（已知問題：按 Enter 不會送出，標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_submit_login_by_enter(login_service, login_path, email, password, expected_message):
    login_service.submit_login_by_enter_and_verify(login_path, email, password, expected_message)

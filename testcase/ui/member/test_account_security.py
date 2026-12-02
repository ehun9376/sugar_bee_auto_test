import allure


@allure.feature("Sugarbee UI Test")
@allure.story("變更密碼")
@allure.title("變更密碼輸入無效時被擋下")
@allure.description("在 /app/settingpassword 輸入空白、不一致、太短、舊密碼錯誤的組合，確認跳出對應提示且停留在原頁（舊密碼一律是錯的，不會真的改到密碼）")
@allure.severity(allure.severity_level.NORMAL)
def test_change_password_with_invalid_input(account_security_service, password_path, old_password, new_password,
                                            confirm_password, expected_message):
    account_security_service.change_password_with_invalid_input_and_verify(
        password_path, old_password, new_password, confirm_password, expected_message)


@allure.feature("Sugarbee UI Test")
@allure.story("電子信箱驗證")
@allure.title("信箱格式錯誤時不發送驗證碼")
@allure.description("在 /app/emailverify 輸入格式錯誤的信箱後按「發送驗證碼」，確認跳出格式錯誤提示（不會寄出驗證信）")
@allure.severity(allure.severity_level.MINOR)
def test_send_email_code_with_invalid_email(account_security_service, email_verify_path, email, expected_message):
    account_security_service.send_email_code_with_invalid_email_and_verify(email_verify_path, email, expected_message)


@allure.feature("Sugarbee UI Test")
@allure.story("變更密碼")
@allure.title("真的變更密碼並改回")
@allure.description("在 /app/settingpassword 把密碼改成臨時密碼，確認提示成功並導到個人頁；再用 API 確認新密碼能登入、舊密碼被拒絕；測完由 fixture 用 API 改回原密碼並確認能登入")
@allure.severity(allure.severity_level.CRITICAL)
def test_change_password_full_flow(password_accounts, account_security_service, user_api_service, password_path,
                                   temp_suffix, expected_message):
    original, temp = password_accounts
    account_security_service.change_password_and_verify(password_path, original, temp, expected_message)
    user_api_service.login_with_email_and_verify(temp)
    user_api_service.login_rejected_and_verify(original)


@allure.feature("Sugarbee UI Test")
@allure.story("手機驗證")
@allure.title("手機號碼格式錯誤時不發送簡訊")
@allure.description("在 /app/phoneverify 輸入格式錯誤的手機號碼後發送簡訊驗證碼，確認跳出提示（不會發簡訊）")
@allure.severity(allure.severity_level.MINOR)
def test_send_phone_code_with_invalid_phone(account_security_service, phone_verify_path, phone, expected_message):
    account_security_service.send_phone_code_with_invalid_phone_and_verify(phone_verify_path, phone, expected_message)

import allure


@allure.feature("Sugarbee UI Test")
@allure.story("註冊")
@allure.title("註冊精靈前進與返回")
@allure.description("在 /register 第 1 步按「繼續」到第 2 步，再按返回回到第 1 步（不建立帳號）")
@allure.severity(allure.severity_level.NORMAL)
def test_go_through_register_steps(register_service, register_path):
    register_service.go_through_register_steps_and_verify(register_path)


@allure.feature("Sugarbee UI Test")
@allure.story("註冊")
@allure.title("註冊時以無效信箱 / 手機發送驗證碼")
@allure.description("在註冊第 2 步輸入格式錯誤的信箱或手機號碼後發送驗證碼，確認跳出對應提示（不會寄信 / 發簡訊）")
@allure.severity(allure.severity_level.NORMAL)
def test_send_register_code_with_invalid_input(register_service, register_path, field, field_label, value,
                                               expected_message):
    register_service.send_register_code_with_invalid_input_and_verify(register_path, field, field_label, value,
                                                                     expected_message)


@allure.feature("Sugarbee UI Test")
@allure.story("註冊")
@allure.title("註冊資料未填按下一步")
@allure.description("在註冊第 2 步什麼都不填直接按「下一步」，確認跳出提示並停在第 2 步")
@allure.severity(allure.severity_level.MINOR)
def test_go_next_with_empty_register_form(register_service, register_path, expected_message):
    register_service.go_next_with_empty_form_and_verify(register_path, expected_message)

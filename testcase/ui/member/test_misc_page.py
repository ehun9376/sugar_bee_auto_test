import allure


@allure.feature("Sugarbee UI Test")
@allure.story("頭像框")
@allure.title("頭像框頁顯示餘額與使用中的頭像框")
@allure.description("前置用 API 取得蜂蜜餘額；開啟 /app/avatar-frame，確認餘額正確、預設頭像框為使用中（不兌換其他頭像框）")
@allure.severity(allure.severity_level.MINOR)
def test_open_avatar_frame(misc_page_service, avatar_frame_path, honey_status, frame_name):
    misc_page_service.open_avatar_frame_and_verify(avatar_frame_path, honey_status.honey_balance, frame_name)


@allure.feature("Sugarbee UI Test")
@allure.story("真人認證")
@allure.title("真人認證顯示專屬驗證密語")
@allure.description("前置用 API 取得 user id；開啟 /app/realverify，確認驗證密語為「Sugarbee + user id 後 4 碼」（不錄影）")
@allure.severity(allure.severity_level.MINOR)
def test_open_real_verify(misc_page_service, real_verify_path, my_profile, prefix, digits):
    misc_page_service.open_real_verify_and_verify(real_verify_path, my_profile.id, prefix, digits)


@allure.feature("Sugarbee UI Test")
@allure.story("互動指南")
@allure.title("互動指南前往部落格")
@allure.description("開啟 /app/guide，確認標題，點「看全部」導到 /blog")
@allure.severity(allure.severity_level.MINOR)
def test_open_guide(misc_page_service, guide_path, heading, blog_path):
    misc_page_service.open_guide_and_verify(guide_path, heading, blog_path)


@allure.feature("Sugarbee UI Test")
@allure.story("新手導覽")
@allure.title("新手導覽走完全部步驟")
@allure.description("開啟 /app/onboarding，一路按「下一步」到最後一步，按「先逛逛」回到會員首頁，並記錄已看過導覽")
@allure.severity(allure.severity_level.MINOR)
def test_go_through_onboarding(misc_page_service, onboarding_path, member_home_path, total):
    misc_page_service.go_through_onboarding_and_verify(onboarding_path, total, member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("新手導覽")
@allure.title("略過新手導覽")
@allure.description("開啟 /app/onboarding，按「略過」回到會員首頁")
@allure.severity(allure.severity_level.MINOR)
def test_skip_onboarding(misc_page_service, onboarding_path, member_home_path):
    misc_page_service.skip_onboarding_and_verify(onboarding_path, member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("活動頁")
@allure.title("已結束的活動頁")
@allure.description("開啟已結束的活動頁，確認顯示活動結束訊息，「查看會員方案」導到方案頁（不購買）")
@allure.severity(allure.severity_level.MINOR)
def test_open_ended_event(misc_page_service, event_path, heading, ended_message, plan_path):
    misc_page_service.open_ended_event_and_verify(event_path, heading, ended_message, plan_path)


@allure.feature("Sugarbee UI Test")
@allure.story("LINE 綁定")
@allure.title("LINE 綁定連結參數")
@allure.description("開啟 /app/settingline，確認「連結 LINE 帳號」的授權網址與 OAuth 參數正確（不點擊、不綁定）")
@allure.severity(allure.severity_level.MINOR)
def test_open_line_binding(misc_page_service, setting_line_path, authorize_url, expected_params):
    misc_page_service.open_line_binding_and_verify(setting_line_path, authorize_url, expected_params)

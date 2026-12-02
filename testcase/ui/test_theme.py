import allure


@allure.feature("Sugarbee UI Test")
@allure.story("深色模式")
@allure.title("首頁切換深色模式")
@allure.description("在首頁點擊深色模式按鈕，確認 html 的 dark class 切換，且 localStorage 的 sugarbee-theme 同步更新")
@allure.severity(allure.severity_level.MINOR)
def test_toggle_theme(theme_service, landing_path):
    theme_service.toggle_theme_and_verify(landing_path)



@allure.feature("Sugarbee UI Test")
@allure.story("深色模式")
@allure.title("深色模式重新整理後保留")
@allure.description("在首頁切換深色模式後重新整理，確認主題維持切換後的狀態")
@allure.severity(allure.severity_level.MINOR)
def test_toggle_theme_keep_after_reload(theme_service, landing_path):
    theme_service.toggle_theme_and_keep_after_reload_and_verify(landing_path)

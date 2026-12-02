import allure


@allure.feature("Sugarbee UI Test")
@allure.story("開啟通知提示")
@allure.title("首次進入會員區跳出開啟通知視窗")
@allure.description("前置模擬瀏覽器通知權限「尚未決定」；進入會員首頁，確認跳出「開啟即時通知」視窗，且有「開啟通知」「稍後再說」兩個按鈕")
@allure.severity(allure.severity_level.NORMAL)
def test_show_notification_prompt(notification_permission_undecided, notification_prompt_service, member_home_path):
    notification_prompt_service.show_notification_prompt_and_verify(member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("開啟通知提示")
@allure.title("通知視窗點稍後再說")
@allure.description("前置模擬瀏覽器通知權限「尚未決定」；點「稍後再說」，確認視窗關閉、記錄約 7 天後才再提示，且重新進入不再跳出")
@allure.severity(allure.severity_level.NORMAL)
def test_dismiss_notification_prompt(notification_permission_undecided, notification_prompt_service,
                                     member_home_path, dismiss_days):
    notification_prompt_service.dismiss_notification_prompt_and_verify(member_home_path, dismiss_days)


@allure.feature("Sugarbee UI Test")
@allure.story("開啟通知提示")
@allure.title("通知視窗點開啟通知但瀏覽器拒絕")
@allure.description("前置模擬瀏覽器通知權限「尚未決定」且會回覆拒絕；點「開啟通知」，確認改顯示「開啟網站設定」教學（不在伺服器註冊推播）")
@allure.severity(allure.severity_level.NORMAL)
def test_enable_notification_when_browser_denies(notification_permission_undecided, notification_prompt_service,
                                                 member_home_path):
    notification_prompt_service.enable_notification_when_browser_denies_and_verify(member_home_path)

import allure


@allure.feature("Sugarbee UI Test")
@allure.story("通知")
@allure.title("開啟通知頁")
@allure.description("開啟 /app/notify，確認有「已全部讀取」按鈕，且看得到所有帳號都會收到的系統公告")
@allure.severity(allure.severity_level.NORMAL)
def test_open_notifications(notify_service, notify_path, expected_title):
    notify_service.open_notifications_and_verify(notify_path, expected_title)

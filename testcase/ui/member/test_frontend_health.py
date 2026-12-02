import allure


@allure.feature("Sugarbee UI Test")
@allure.story("前端錯誤")
@allure.title("會員頁沒有 JS 錯誤")
@allure.description("開啟會員頁並等網路閒置，確認沒有未捕捉的 JS 例外或 console.error")
@allure.severity(allure.severity_level.NORMAL)
def test_open_member_page_without_errors(frontend_health_service, path):
    frontend_health_service.open_page_without_errors_and_verify(path)



@allure.feature("Sugarbee UI Test")
@allure.story("效能")
@allure.title("會員頁載入時間在門檻內")
@allure.description("開啟會員頁，確認 DOMContentLoaded 與 load 時間都在 yaml 設定的門檻內（門檻刻意放寬，用來抓明顯退步）")
@allure.severity(allure.severity_level.MINOR)
def test_open_member_page_within_budget(frontend_health_service, path, dcl_budget_ms, load_budget_ms):
    frontend_health_service.open_page_within_budget_and_verify(path, dcl_budget_ms, load_budget_ms)



@allure.feature("Sugarbee UI Test")
@allure.story("手機版排版")
@allure.title("會員頁手機寬度沒有橫向捲軸")
@allure.description("以手機寬度開啟會員頁，確認內容寬度不超過畫面寬度")
@allure.severity(allure.severity_level.NORMAL)
def test_open_member_page_without_horizontal_scroll(frontend_health_service, path, width, height):
    frontend_health_service.open_page_without_horizontal_scroll_and_verify(path, width, height)



@allure.feature("Sugarbee UI Test")
@allure.story("無障礙")
@allure.title("會員頁圖示按鈕都有名稱")
@allure.description("檢查看得到的按鈕與連結都有可讀名稱（文字、aria-label、title、img alt），已知缺少的數量列在 yaml")
@allure.severity(allure.severity_level.MINOR)
def test_open_member_page_with_named_controls(frontend_health_service, path, known_unnamed):
    frontend_health_service.open_page_with_named_controls_and_verify(path, known_unnamed)



@allure.feature("Sugarbee UI Test")
@allure.story("效能")
@allure.title("會員頁 Core Web Vitals")
@allure.description("以桌機 / 手機寬度開啟會員頁，確認版面跳動（CLS）≤ 0.1、LCP 在門檻內（會員首頁的已知跳動標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_member_page_within_web_vitals(frontend_health_service, path, width, height, max_cls, max_lcp_ms):
    frontend_health_service.open_page_within_web_vitals_and_verify(path, width, height, max_cls, max_lcp_ms)

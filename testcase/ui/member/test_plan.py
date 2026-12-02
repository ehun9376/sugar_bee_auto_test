import allure


@allure.feature("Sugarbee UI Test")
@allure.story("會員方案")
@allure.title("從導覽列進入會員方案頁")
@allure.description("在會員首頁點導覽列「會員方案」，確認進入 /app/plan，各 VIP 方案與權益說明都有顯示（只瀏覽，不訂閱）")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_plan_page_from_nav(plan_service, member_home_path, plan_path, durations):
    plan_service.open_plan_page_from_nav_and_verify(member_home_path, plan_path, durations)


@allure.feature("Sugarbee UI Test")
@allure.story("會員方案")
@allure.title("選取 VIP 方案")
@allure.description("在方案頁點一個 VIP 方案，確認卡片價格正確、仍停在方案頁，且底部訂閱按鈕文字更新為該方案（不點擊訂閱）")
@allure.severity(allure.severity_level.NORMAL)
def test_select_plan_option(plan_service, plan_path, duration, price, period):
    plan_service.select_plan_option_and_verify(plan_path, duration, price, period)


@allure.feature("Sugarbee UI Test")
@allure.story("會員方案")
@allure.title("查看黑卡介紹")
@allure.description("在方案頁點黑卡「了解詳情」，確認進入黑卡介紹頁並顯示價格（不點擊購買）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_black_card_detail(plan_service, plan_path, black_card_path, price_text):
    plan_service.open_black_card_detail_and_verify(plan_path, black_card_path, price_text)


@allure.feature("Sugarbee UI Test")
@allure.story("會員方案")
@allure.title("查看天使卡介紹")
@allure.description("開啟 /app/plan/angelcard，確認標題與價格（不購買）")
@allure.severity(allure.severity_level.MINOR)
def test_open_angel_card_detail(plan_service, angel_card_path, price_text):
    plan_service.open_angel_card_detail_and_verify(angel_card_path, price_text)


@allure.feature("Sugarbee UI Test")
@allure.story("會員方案")
@allure.title("非黑卡會員無法進入黑卡專屬頁")
@allure.description("前置用 API 確認是免費會員；開啟黑卡專屬頁，確認被導到黑卡介紹頁")
@allure.severity(allure.severity_level.NORMAL)
def test_open_black_card_only_page(free_member, plan_service, path, redirect_path):
    plan_service.open_black_card_only_page_and_verify(path, redirect_path)

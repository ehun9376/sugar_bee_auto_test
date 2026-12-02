import allure


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("已登入開啟會員首頁顯示分頁與推薦名單")
@allure.description("前置用 API 登入取得 token，開啟 /app/home 確認沒被導回登入頁、三個分頁都在、推薦列表有候選人")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_member_home(member_home_service, member_home_path):
    member_home_service.open_member_home_and_verify(member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("誰看過我的人數與 API 一致")
@allure.description("前置用 API 取得瀏覽統計；在會員首頁切到「誰看過我」，確認看過你、回了你的人數和 API 一致（不花蜂蜜解鎖）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_visitors_tab(member_home_service, member_home_path, view_history_summary):
    member_home_service.open_visitors_tab_and_verify(member_home_path, view_history_summary)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("沒有定位權限時查看誰在附近")
@allure.description("瀏覽器未授權定位時切到「誰在附近」，確認提示需要定位權限（不授權定位，避免上傳位置讓別人在附近看到這個帳號）")
@allure.severity(allure.severity_level.MINOR)
def test_open_nearby_tab_without_location(member_home_service, member_home_path):
    member_home_service.open_nearby_tab_without_location_and_verify(member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("已停用的路由導到新頁面")
@allure.description("開啟已停用的舊功能網址（社群、論壇、tycoon 方案），確認會被導到對應的新頁面")
@allure.severity(allure.severity_level.MINOR)
def test_open_retired_route(member_home_service, retired_path, target_path):
    member_home_service.open_retired_route_and_verify(retired_path, target_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("有定位權限時查看誰在附近")
@allure.description("前置授權定位並設定模擬位置；切到「誰在附近」，確認前幾位依距離由近到遠排列，免費會員顯示「VIP 會員限定」")
@allure.severity(allure.severity_level.NORMAL)
def test_open_nearby_tab_with_location(location_granted, member_home_service, member_home_path, is_free_member,
                                       latitude, longitude, check_count):
    member_home_service.open_nearby_tab_with_location_and_verify(member_home_path, check_count, is_free_member)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("點首頁黑卡 banner")
@allure.description("在會員首頁點黑卡 banner，確認導到黑卡介紹頁（不購買）")
@allure.severity(allure.severity_level.MINOR)
def test_open_black_card_from_banner(member_home_service, member_home_path, black_card_path):
    member_home_service.open_black_card_from_banner_and_verify(member_home_path, black_card_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("手機版底部導覽")
@allure.description("以手機寬度開啟會員首頁，點底部導覽項目，確認導到對應頁面")
@allure.severity(allure.severity_level.NORMAL)
def test_open_page_from_mobile_nav(member_home_service, member_home_path, width, height, label, target):
    member_home_service.open_page_from_mobile_nav_and_verify(member_home_path, width, height, label, target)


@allure.feature("Sugarbee UI Test")
@allure.story("登入狀態")
@allure.title("已登入時開啟訪客頁導到會員首頁")
@allure.description("已登入時開啟登入頁 / 註冊頁，確認被導到 /app/home")
@allure.severity(allure.severity_level.NORMAL)
def test_open_guest_page_when_logged_in(member_home_service, member_home_path, guest_path):
    member_home_service.open_guest_page_when_logged_in_and_verify(guest_path, member_home_path)


@allure.feature("Sugarbee UI Test")
@allure.story("會員首頁")
@allure.title("首頁無限捲動載入更多候選人")
@allure.description("在會員首頁往下捲動，確認載入更多候選人、沒有重複、原本的卡片仍在（只看不按讚）")
@allure.severity(allure.severity_level.NORMAL)
def test_scroll_home_candidates(member_home_service, member_home_path, scroll_times, scroll_px, min_new_cards):
    member_home_service.scroll_home_candidates_and_verify(member_home_path, scroll_times, scroll_px, min_new_cards)

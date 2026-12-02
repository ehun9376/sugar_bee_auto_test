import allure


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("開啟頭像選單")
@allure.description("前置用 API 取得暱稱並確認是免費會員；點右上角頭像，確認選單顯示自己的暱稱與「未訂閱」")
@allure.severity(allure.severity_level.NORMAL)
def test_open_avatar_menu(free_member, member_header_service, member_home_path, my_profile, plan_status):
    member_header_service.open_avatar_menu_and_verify(member_home_path, my_profile.name, plan_status)


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("從頭像選單進入各頁")
@allure.description("點右上角頭像後點選單項目，確認導到對應網址（「訂閱」只導到方案頁，不付款）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_page_from_avatar_menu(member_header_service, member_home_path, label, target_path):
    member_header_service.open_page_from_avatar_menu_and_verify(member_home_path, label, target_path)


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("點通知鈴鐺進入通知頁")
@allure.description("點右上角通知鈴鐺，確認導到 /app/notify")
@allure.severity(allure.severity_level.MINOR)
def test_open_notify_from_bell(member_header_service, member_home_path, notify_path):
    member_header_service.open_notify_from_bell_and_verify(member_home_path, notify_path)


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("從頭像選單登出")
@allure.description("前置另外用 API 登入取得新 token（不影響其他測試）；從頭像選單點「登出」，確認回到登入頁且 localStorage 的 userToken 已清除")
@allure.severity(allure.severity_level.CRITICAL)
def test_logout_from_avatar_menu(fresh_member_session, member_header_service, member_home_path, login_path):
    member_header_service.logout_from_avatar_menu_and_verify(member_home_path, login_path)


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("點蜂蜜浮動按鈕進入蜂蜜中心")
@allure.description("在會員首頁點右側的蜂蜜浮動按鈕，確認導到 /app/honey")
@allure.severity(allure.severity_level.MINOR)
def test_open_honey_from_floating_button(member_header_service, member_home_path, honey_path):
    member_header_service.open_honey_from_floating_button_and_verify(member_home_path, honey_path)


@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("登出後按上一頁不會回到會員區")
@allure.description("前置另外用 API 登入取得新 token；從頭像選單登出後按瀏覽器上一頁，確認停在 / 導回登入頁且沒有 token")
@allure.severity(allure.severity_level.CRITICAL)
def test_go_back_after_logout(fresh_member_session, member_header_service, member_home_path, login_path):
    member_header_service.go_back_after_logout_and_verify(member_home_path, login_path)



@allure.feature("Sugarbee UI Test")
@allure.story("頭像選單")
@allure.title("多分頁：一個分頁登出，另一個分頁也失去登入")
@allure.description("前置另外用 API 登入取得新 token，並在同一個瀏覽器開第二個分頁；在分頁 A 登出後，"
                    "分頁 B 的下一個動作應被導回登入頁（分頁 B 不會即時同步登出，已回報）")
@allure.severity(allure.severity_level.CRITICAL)
def test_logout_in_one_tab(fresh_member_session, second_tab, member_header_service, member_home_path, login_path,
                           other_tab_path):
    member_header_service.logout_in_one_tab_and_verify_other_tab(member_home_path, login_path, other_tab_path, second_tab)

import allure


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜頁顯示餘額與等級")
@allure.description("前置用 API 取得蜂蜜餘額與等級；開啟 /app/honey，確認畫面上的餘額與等級和 API 一致")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_honey_page(honey_service, honey_path, honey_status):
    honey_service.open_honey_page_and_verify(honey_path, honey_status)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("從蜂蜜頁進入各功能")
@allure.description("在蜂蜜頁點「蜂蜜明細 / 每日轉盤 / 排行榜」，確認導到對應網址（只瀏覽，不轉轉盤、不購買）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_honey_section(honey_service, honey_path, label, section_path):
    honey_service.open_honey_section_and_verify(honey_path, label, section_path)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜明細顯示餘額與本月收支")
@allure.description("前置用 API 取得蜂蜜餘額與本月收支；開啟蜂蜜明細，確認目前餘額、本月賺、本月花和 API 一致")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_honey_transactions(honey_service, honey_transactions_path, honey_status, honey_summary):
    honey_service.open_honey_transactions_and_verify(honey_transactions_path, honey_status, honey_summary)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜明細篩選")
@allure.description("前置用 API 取得蜂蜜明細；點篩選按鈕，確認按鈕變成選取狀態，且有無紀錄的提示與 API 資料一致")
@allure.severity(allure.severity_level.NORMAL)
def test_filter_honey_transactions(honey_service, honey_transactions_path, honey_transactions, label, direction):
    honey_service.filter_honey_transactions_and_verify(honey_transactions_path, label, direction, honey_transactions)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("排行榜顯示我的名次")
@allure.description("前置用 API 取得排行榜中自己的資料；開啟排行榜，確認「我的排名」的名次與蜂蜜數和 API 一致")
@allure.severity(allure.severity_level.NORMAL)
def test_open_honey_leaderboard(honey_service, honey_leaderboard_path, my_leaderboard_entry):
    honey_service.open_leaderboard_and_verify(honey_leaderboard_path, my_leaderboard_entry)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜商店顯示蜂蜜包")
@allure.description("前置用 API 取得蜂蜜餘額與蜂蜜包；開啟 /app/honey/store，確認餘額與每個蜂蜜包的價格、總蜂蜜數和 API 一致（不購買）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_honey_store(honey_service, honey_store_path, honey_status, honey_packs):
    honey_service.open_honey_store_and_verify(honey_store_path, honey_status, honey_packs)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜道具頁顯示道具與價格")
@allure.description("前置用 API 取得蜂蜜餘額；開啟 /app/honey/shop，確認餘額正確，且主要道具的蜂蜜價格正確（不兌換）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_honey_shop(honey_service, honey_shop_path, honey_status, items):
    honey_service.open_honey_shop_and_verify(honey_shop_path, honey_status, items)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("從蜂蜜頁任務前往對應功能")
@allure.description("在蜂蜜頁點任務的前往按鈕，確認導到對應頁面（只導頁，不完成任務）")
@allure.severity(allure.severity_level.MINOR)
def test_open_honey_task(honey_service, honey_path, label, target_path):
    honey_service.open_honey_task_and_verify(honey_path, label, target_path)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("蜂蜜不足時查看道具")
@allure.description("前置用 API 確認餘額低於道具價格；點道具打開說明，確認顯示目前餘額與還差多少，按「關閉」後說明關閉（不按「使用」，不會扣蜂蜜）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_shop_item_with_insufficient_honey(insufficient_honey, honey_service, honey_shop_path, name, cost):
    honey_service.open_shop_item_with_insufficient_honey_and_verify(honey_shop_path, name, cost, insufficient_honey)


@allure.feature("Sugarbee UI Test")
@allure.story("蜂蜜")
@allure.title("每日免費轉盤")
@allure.description("前置用 API 確認今天還能免費抽；在轉盤頁按「每日首抽1次」，確認顯示抽中結果，"
                    "再用 API 確認免費次數已用掉、沒有扣蜂蜜且獎勵正確入帳（不付費重抽；每天只能跑一次）")
@allure.severity(allure.severity_level.NORMAL)
def test_spin_daily_free_wheel(free_wheel_available, honey_service, honey_api_service, member_token,
                               honey_wheel_path):
    prize_honey = honey_service.spin_daily_free_wheel_and_verify(honey_wheel_path)
    honey_api_service.get_wheel_after_free_spin_and_verify(member_token, free_wheel_available, prize_honey)

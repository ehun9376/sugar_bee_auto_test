import allure


@allure.feature("Sugarbee UI Test")
@allure.story("推薦好友")
@allure.title("推薦好友頁顯示推薦碼與戰績")
@allure.description("前置用 API 取得推薦碼與推薦戰績；開啟 /app/referral，確認推薦碼、專屬連結與戰績和 API 一致（不點複製）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_referral(account_record_service, referral_path, base_url, my_profile, referral_stats):
    account_record_service.open_referral_and_verify(referral_path, base_url, my_profile.my_referral_code, referral_stats)


@allure.feature("Sugarbee UI Test")
@allure.story("折扣券")
@allure.title("我的折扣券與 API 一致")
@allure.description("前置用 API 取得我的折扣券；開啟 /app/mycoupons，確認每張券的折扣碼、活動名稱、折抵金額都有顯示（不點預備下次續費）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_my_coupons(account_record_service, coupons_path, my_coupons):
    account_record_service.open_my_coupons_and_verify(coupons_path, my_coupons)


@allure.feature("Sugarbee UI Test")
@allure.story("購買記錄")
@allure.title("購買記錄筆數與 API 一致")
@allure.description("前置用 API 取得購買記錄筆數；開啟 /app/purchaserecord，確認總筆數一致，0 筆時顯示空狀態")
@allure.severity(allure.severity_level.NORMAL)
def test_open_purchase_record(account_record_service, purchase_record_path, purchase_count):
    account_record_service.open_purchase_record_and_verify(purchase_record_path, purchase_count)


@allure.feature("Sugarbee UI Test")
@allure.story("購買記錄")
@allure.title("沒有購買記錄時前往方案頁")
@allure.description("前置用 API 確認沒有購買記錄；在購買記錄空狀態點「前往方案頁」，確認導到 /app/plan（不購買）")
@allure.severity(allure.severity_level.MINOR)
def test_go_to_plan_from_empty_purchase_record(no_purchase_record, account_record_service, purchase_record_path,
                                               plan_path):
    account_record_service.go_to_plan_from_empty_purchase_record_and_verify(purchase_record_path, plan_path)


@allure.feature("Sugarbee UI Test")
@allure.story("封鎖名單")
@allure.title("封鎖名單與 API 一致")
@allure.description("前置用 API 取得封鎖人數；開啟 /app/block，確認 0 人時顯示「沒有封鎖的用戶」（不解除封鎖）")
@allure.severity(allure.severity_level.MINOR)
def test_open_block_list(account_record_service, block_path, blacklist_count):
    account_record_service.open_block_list_and_verify(block_path, blacklist_count)

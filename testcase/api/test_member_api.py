import allure


@allure.feature("Sugarbee API Test")
@allure.story("授權")
@allure.title("會員 API 沒有有效 token 時拒絕存取")
@allure.description("對需要登入的 API 分別不帶 token、帶假 token 呼叫，確認都被拒絕（不帶 token 目前回 400，依規範應為 401，已回報）")
@allure.severity(allure.severity_level.CRITICAL)
def test_access_member_api_without_valid_token(auth_check_api_service, endpoint, fake_token, no_token_status,
                                               fake_token_status):
    auth_check_api_service.access_member_api_without_valid_token_and_verify(
        endpoint, fake_token, no_token_status, fake_token_status)


@allure.feature("Sugarbee API Test")
@allure.story("資料一致性")
@allure.title("蜂蜜帳目一致")
@allure.description("比對 /honey/me、/honey/transactions、/honey/summary：餘額 = 明細加總、累計賺取 = 收入加總、本月收支 = 本月明細")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_honey_ledger_consistent(honey_api_service, member_token):
    honey_api_service.get_honey_ledger_consistent_and_verify(member_token)


@allure.feature("Sugarbee API Test")
@allure.story("資料一致性")
@allure.title("每日互動額度一致")
@allure.description("取得 /honey/interaction-quota，確認已用 + 剩餘 = 每日上限 + 加購次數")
@allure.severity(allure.severity_level.NORMAL)
def test_get_interaction_quota_consistent(honey_api_service, member_token):
    honey_api_service.get_interaction_quota_consistent_and_verify(member_token)


@allure.feature("Sugarbee API Test")
@allure.story("每日登入")
@allure.title("每日登入獎勵不重複發放")
@allure.description("前置：本次執行一開始已用 API 登入（今天的獎勵已領）；再登入一次，確認 already_claimed 為 true 且沒有再加蜂蜜")
@allure.severity(allure.severity_level.NORMAL)
def test_login_again_without_duplicate_reward(daily_login_claimed, user_api_service, member_account):
    user_api_service.login_again_without_duplicate_reward_and_verify(member_account)

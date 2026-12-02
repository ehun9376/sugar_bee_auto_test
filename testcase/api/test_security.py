import allure


@allure.feature("Sugarbee API Test")
@allure.story("API 合約")
@allure.title("會員 API 回應符合合約")
@allure.description("呼叫會員 API，逐筆檢查回應的必要欄位存在且型別正確（strict，不做隱式轉換；可為 null 的欄位依實際資料標註）")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_member_api_matching_contract(security_api_service, member_token, endpoint):
    security_api_service.get_member_api_matching_contract_and_verify(endpoint, member_token)


@allure.feature("Sugarbee API Test")
@allure.story("安全性")
@allure.title("安全標頭")
@allure.description("檢查網站頁面與 API 的安全標頭：必要的需存在且正確；已知缺少 / 會洩漏資訊的標頭列在 yaml，狀態改變時測試會提醒更新")
@allure.severity(allure.severity_level.NORMAL)
def test_get_security_headers(security_api_service, target, path, required, known_missing, known_leaky):
    security_api_service.get_security_headers_and_verify(target, path, required, known_missing, known_leaky)


@allure.feature("Sugarbee API Test")
@allure.story("安全性")
@allure.title("API 跨網域（CORS）只允許自家網站")
@allure.description("從不同來源網域對 API 發 CORS 預檢，確認自家網站被允許、其他網域不被允許")
@allure.severity(allure.severity_level.CRITICAL)
def test_preflight_cors(security_api_service, origin, allowed):
    security_api_service.preflight_cors_and_verify(origin, allowed)


@allure.feature("Sugarbee API Test")
@allure.story("安全性")
@allure.title("登入 token 有效期限與內容")
@allure.description("解碼登入取得的 JWT（不驗簽、不輸出 token），確認演算法、有 exp、有效期不超過上限，且 userId 與 /user/me 一致")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_token_claims(security_api_service, member_token, my_user_id, max_days, allowed_algs):
    security_api_service.get_token_claims_and_verify(member_token, max_days, allowed_algs, my_user_id)

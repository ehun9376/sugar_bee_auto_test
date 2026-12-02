import re
from datetime import datetime, timezone

import allure
from pydantic import ValidationError

from api.model.security_model import TokenClaims
from api.model.user_model import AuthToken
from api.operation.contract_operation import ContractOperation
from api.operation.security_operation import SecurityOperation
from core.rest_client import RestClient


class SecurityApiService:
    def __init__(self, site_client: RestClient, api_client: RestClient):
        self.security = SecurityOperation(site_client, api_client)
        self.contract = ContractOperation(api_client)

    @allure.step("API 檢查 {target} 的安全標頭")
    def get_security_headers_and_verify(self, target: str, path: str, required: dict, known_missing: list[str],
                                        known_leaky: list[str]) -> dict:
        """target 為 site 或 api；回傳實際的標頭"""
        if target == "site":
            _, headers = self.security.get_site_headers(path)
        elif target == "api":
            _, headers = self.security.get_api_headers()
        else:
            raise ValueError(f"未知的 target：{target}")
        for name, pattern in required.items():
            value = headers.get(name.lower())
            assert value is not None, f"{target} 缺少安全標頭 {name}"
            assert re.search(pattern, value), f"{target} 的 {name} 應符合 {pattern}，實際 {value}"
        now_present = [h for h in known_missing if h.lower() in headers]
        assert not now_present, f"{target} 這些標頭已經補上，請從 yaml 的 known_missing 移到 required：{now_present}"
        now_gone = [h for h in known_leaky if h.lower() not in headers]
        assert not now_gone, f"{target} 這些洩漏資訊的標頭已移除，請從 yaml 的 known_leaky 刪掉：{now_gone}"
        return headers

    @allure.step("API 從 {origin} 發 CORS 預檢，是否允許應為 {allowed}")
    def preflight_cors_and_verify(self, origin: str, allowed: bool) -> str | None:
        result = self.security.get_cors_preflight(origin)
        assert result.status < 500, f"CORS 預檢不應回 5xx，實際 {result.status}"
        if allowed:
            assert result.allow_origin == origin, f"{origin} 應被允許，Access-Control-Allow-Origin 實際為 {result.allow_origin}"
        else:
            assert result.allow_origin not in (origin, "*"), \
                f"{origin} 不應被允許，Access-Control-Allow-Origin 卻是 {result.allow_origin}"
        return result.allow_origin

    @allure.step("API 檢查登入 token 的有效期限（不超過 {max_days} 天）與內容")
    def get_token_claims_and_verify(self, token: AuthToken, max_days: int, allowed_algs: list[str],
                                    expected_user_id: int) -> TokenClaims:
        claims = self.security.decode_token_claims(token)
        assert claims.alg in allowed_algs, f"JWT 演算法應為 {allowed_algs}，實際 {claims.alg}"
        assert claims.exp is not None, "JWT 沒有 exp，token 永不過期"
        lifetime_days = (claims.exp - claims.iat) / 86400
        assert lifetime_days <= max_days, f"JWT 有效期 {lifetime_days:.1f} 天，超過 {max_days} 天"
        assert claims.exp > datetime.now(timezone.utc).timestamp(), "剛登入取得的 token 不應已過期"
        assert claims.user_id == expected_user_id, "JWT 的 userId 與 /user/me 不一致"
        return claims

    @allure.step("API {endpoint} 的回應應符合合約（欄位齊全、型別正確）")
    def get_member_api_matching_contract_and_verify(self, endpoint: str, token: AuthToken) -> int:
        """回傳 status code"""
        try:
            status, body = self.contract.get_contract(endpoint, token)
        except ValidationError as e:
            problems = "；".join(f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in e.errors()[:5])
            raise AssertionError(f"{endpoint} 回應不符合合約（共 {e.error_count()} 處）：{problems}") from None
        assert status == 200, f"{endpoint} 狀態碼應為 200，實際 {status}"
        return status

import base64
import json

from api.model.security_model import CorsPreflight, TokenClaims
from api.model.user_model import AuthToken
from api.path.site_path import SitePath
from api.path.user_path import UserPath
from core.rest_client import RestClient

_HEADERS = {"User-Agent": "Mozilla/5.0 (sugarbee-autotest)", "Accept": "application/json"}


class SecurityOperation:
    def __init__(self, site_client: RestClient, api_client: RestClient):
        self.site = SitePath(site_client)
        self.user = UserPath(api_client)

    def get_site_headers(self, path: str) -> tuple[int, dict]:
        """網站頁面的回應標頭（key 轉小寫）"""
        res = self.site.get_read_page(path, _HEADERS)
        return res.status_code, {k.lower(): v for k, v in res.headers.items()}

    def get_api_headers(self) -> tuple[int, dict]:
        """API 的回應標頭（不帶 token 呼叫 /user/me，只看標頭）"""
        res = self.user.get_read_user_me(None, _HEADERS)
        return res.status_code, {k.lower(): v for k, v in res.headers.items()}

    def get_cors_preflight(self, origin: str) -> CorsPreflight:
        res = self.user.options_preflight_user_me(origin, "GET", "authorization")
        return CorsPreflight(status=res.status_code,
                             allow_origin=res.headers.get("access-control-allow-origin"),
                             allow_credentials=res.headers.get("access-control-allow-credentials"))

    @staticmethod
    def decode_token_claims(token: AuthToken) -> TokenClaims:
        """解碼 JWT header 與 payload（不驗證簽章，不會印出 token）"""
        def part(i: int) -> dict:
            seg = token.value.split(".")[i]
            return json.loads(base64.urlsafe_b64decode(seg + "=" * (-len(seg) % 4)))
        header, payload = part(0), part(1)
        return TokenClaims.model_validate({**payload, "alg": header.get("alg", "")})

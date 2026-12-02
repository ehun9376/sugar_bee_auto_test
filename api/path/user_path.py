"""/user/* API"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class UserPath:
    def __init__(self, client: RestClient):
        self.client = client

    @staticmethod
    def _auth(token: str | None, headers: dict) -> dict:
        return with_auth(headers, token)

    def post_login_user(self, headers: dict, payload: dict) -> requests.Response:
        return self.client.post("/user/login", headers=headers, json=payload)

    def get_read_user_me(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/user/me", headers=self._auth(token, headers))

    def get_read_my_referral(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/user/referral/me", headers=self._auth(token, headers))

    def get_read_my_blacklist(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/user/myBlacklist", headers=self._auth(token, headers))

    def get_read_others_view_history(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/user/othersViewHistory", headers=self._auth(token, headers))

    def put_update_user_password(self, token: str | None, headers: dict, payload: dict) -> requests.Response:
        return self.client.put("/user/updatePassword", headers=self._auth(token, headers), json=payload)

    def put_update_email_notification_preference(self, token: str | None, headers: dict, payload: dict) -> requests.Response:
        return self.client.put("/user/email-notification-preference", headers=self._auth(token, headers), json=payload)

    def get_read_firebase_token(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/user/firebase-token", headers=self._auth(token, headers))

    def options_preflight_user_me(self, origin: str, method: str, request_headers: str) -> requests.Response:
        """CORS 預檢請求（瀏覽器跨網域呼叫前會先送 OPTIONS）"""
        return self.client.request("OPTIONS", "/user/me", headers={
            "Origin": origin, "Access-Control-Request-Method": method,
            "Access-Control-Request-Headers": request_headers})

    def put_update_user_me(self, token: str | None, headers: dict, payload: dict) -> requests.Response:
        return self.client.put("/user/me", headers=self._auth(token, headers), json=payload)

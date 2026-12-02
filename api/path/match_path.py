"""/match/* API（只有查詢；滑卡 swipe 由 UI 操作，不提供 Path）"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class MatchPath:
    def __init__(self, client: RestClient):
        self.client = client

    @staticmethod
    def _auth(token: str | None, headers: dict) -> dict:
        return with_auth(headers, token)

    def get_read_matches(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/match", headers=self._auth(token, headers))

    def get_read_liked_me(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/match/liked-me", headers=self._auth(token, headers))

    def get_read_likes_sent(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/match/likes-sent", headers=self._auth(token, headers))

    def get_read_match_candidates(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/match/candidates", headers=self._auth(token, headers))

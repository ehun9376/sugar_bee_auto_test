"""/honey/* API"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class HoneyPath:
    def __init__(self, client: RestClient):
        self.client = client

    @staticmethod
    def _auth(token: str | None, headers: dict) -> dict:
        return with_auth(headers, token)

    def get_read_interaction_quota(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/interaction-quota", headers=self._auth(token, headers))

    def get_read_honey_me(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/me", headers=self._auth(token, headers))

    def get_read_honey_transactions(self, token: str | None, headers: dict, params: dict) -> requests.Response:
        return self.client.get("/honey/transactions", headers=self._auth(token, headers), params=params)

    def get_read_honey_summary(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/summary", headers=self._auth(token, headers))

    def get_read_honey_packs(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/packs", headers=self._auth(token, headers))

    def get_read_honey_wheel(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/wheel", headers=self._auth(token, headers))

    def get_read_honey_leaderboard(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/honey/leaderboard", headers=self._auth(token, headers))

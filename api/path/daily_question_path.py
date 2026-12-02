"""/daily-question/* API（只有查詢，沒有送出回答的 Path）"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class DailyQuestionPath:
    def __init__(self, client: RestClient):
        self.client = client

    def get_read_recent_daily_question(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/daily-question/recent", headers=with_auth(headers, token))

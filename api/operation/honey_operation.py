from api.model.honey_model import (WheelStatusResponse, HoneyPacksResponse, HoneyStatusResponse, HoneySummaryResponse, HoneyTransactionsResponse,
                                   InteractionQuotaResponse, LeaderboardResponse)
from api.model.user_model import AuthToken
from api.path.honey_path import HoneyPath
from core.rest_client import RestClient

_HEADERS = {"Accept": "application/json"}


class HoneyOperation:
    """每個方法回傳 (status_code, 成功時的 Response model)"""

    def __init__(self, client: RestClient):
        self.path = HoneyPath(client)

    def get_interaction_quota(self, token: AuthToken) -> tuple[int, InteractionQuotaResponse | None]:
        res = self.path.get_read_interaction_quota(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, InteractionQuotaResponse.model_validate(res.json())

    def get_honey_me(self, token: AuthToken) -> tuple[int, HoneyStatusResponse | None]:
        res = self.path.get_read_honey_me(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, HoneyStatusResponse.model_validate(res.json())

    def get_honey_transactions(self, token: AuthToken, page: int = 1,
                               page_size: int = 20) -> tuple[int, HoneyTransactionsResponse | None]:
        res = self.path.get_read_honey_transactions(token.value, _HEADERS, {"page": page, "pageSize": page_size})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, HoneyTransactionsResponse.model_validate(res.json())

    def get_honey_summary(self, token: AuthToken) -> tuple[int, HoneySummaryResponse | None]:
        res = self.path.get_read_honey_summary(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, HoneySummaryResponse.model_validate(res.json())

    def get_honey_leaderboard(self, token: AuthToken) -> tuple[int, LeaderboardResponse | None]:
        res = self.path.get_read_honey_leaderboard(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, LeaderboardResponse.model_validate(res.json())

    def get_honey_packs(self, token: AuthToken) -> tuple[int, HoneyPacksResponse | None]:
        res = self.path.get_read_honey_packs(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, HoneyPacksResponse.model_validate(res.json())

    def get_wheel(self, token: AuthToken) -> tuple[int, WheelStatusResponse | None]:
        res = self.path.get_read_honey_wheel(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, WheelStatusResponse.model_validate(res.json())

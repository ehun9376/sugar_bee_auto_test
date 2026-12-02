import allure

from api.model.match_model import MatchUser
from api.model.user_model import AuthToken
from api.operation.match_operation import MatchOperation
from core.rest_client import RestClient


class MatchApiService:
    def __init__(self, client: RestClient):
        self.match = MatchOperation(client)

    @allure.step("API 取得配對成功的人數")
    def get_matches_count_and_verify(self, token: AuthToken) -> int:
        status, body = self.match.get_matches(token)
        assert status == 200, f"API 取得配對列表失敗，status={status}"
        assert body is not None, "API 配對列表回應為空"
        return body.count

    @allure.step("API 取得喜歡我的人數")
    def get_liked_me_count_and_verify(self, token: AuthToken) -> int:
        status, body = self.match.get_liked_me(token)
        assert status == 200, f"API 取得喜歡我的列表失敗，status={status}"
        assert body and body.success, "API 喜歡我的回應 success 不為 true"
        return len(body.data)

    @allure.step("API 取得我喜歡的名單")
    def get_likes_sent_and_verify(self, token: AuthToken) -> list[MatchUser]:
        status, body = self.match.get_likes_sent(token)
        assert status == 200, f"API 取得我喜歡的列表失敗，status={status}"
        assert body and body.success, "API 我喜歡的回應 success 不為 true"
        return body.data

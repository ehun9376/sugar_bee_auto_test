from api.model.match_model import LikedMeResponse, LikesSentResponse, MatchesResponse
from api.model.user_model import AuthToken
from api.path.match_path import MatchPath
from core.rest_client import RestClient

_HEADERS = {"Accept": "application/json"}


class MatchOperation:
    """每個方法回傳 (status_code, 成功時的 Response model)"""

    def __init__(self, client: RestClient):
        self.path = MatchPath(client)

    def get_matches(self, token: AuthToken) -> tuple[int, MatchesResponse | None]:
        res = self.path.get_read_matches(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, MatchesResponse.model_validate(res.json())

    def get_liked_me(self, token: AuthToken) -> tuple[int, LikedMeResponse | None]:
        res = self.path.get_read_liked_me(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, LikedMeResponse.model_validate(res.json())

    def get_likes_sent(self, token: AuthToken) -> tuple[int, LikesSentResponse | None]:
        res = self.path.get_read_likes_sent(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, LikesSentResponse.model_validate(res.json())

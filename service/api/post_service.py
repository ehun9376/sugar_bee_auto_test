import allure

from api.model.post_model import Wish
from api.model.user_model import AuthToken
from api.operation.post_operation import PostOperation
from core.rest_client import RestClient


class PostApiService:
    def __init__(self, client: RestClient):
        self.post = PostOperation(client)

    @allure.step("API 取得許願瓶列表（他人的願望）")
    def get_others_wishes_and_verify(self, token: AuthToken) -> list[Wish]:
        status, body = self.post.get_others_wish(token)
        assert status == 200, f"API 取得許願瓶失敗，status={status}"
        assert body is not None, "API 許願瓶回應為空"
        return body.wishes

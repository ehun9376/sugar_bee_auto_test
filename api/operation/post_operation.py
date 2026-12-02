from api.model.post_model import OthersWishResponse
from api.model.user_model import AuthToken
from api.path.post_path import PostPath
from core.rest_client import RestClient


class PostOperation:
    def __init__(self, client: RestClient):
        self.path = PostPath(client)

    def get_others_wish(self, token: AuthToken) -> tuple[int, OthersWishResponse | None]:
        res = self.path.get_read_others_wish(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, OthersWishResponse.model_validate(res.json())

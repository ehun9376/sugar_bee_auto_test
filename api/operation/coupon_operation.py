from api.model.coupon_model import MyCouponResponse
from api.model.user_model import AuthToken
from api.path.coupon_path import CouponPath
from core.rest_client import RestClient


class CouponOperation:
    def __init__(self, client: RestClient):
        self.path = CouponPath(client)

    def get_my_coupon(self, token: AuthToken) -> tuple[int, MyCouponResponse | None]:
        res = self.path.get_read_my_coupon(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, MyCouponResponse.model_validate(res.json())

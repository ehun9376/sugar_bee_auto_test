import allure

from api.model.coupon_model import UserCoupon
from api.model.user_model import AuthToken
from api.operation.coupon_operation import CouponOperation
from core.rest_client import RestClient


class CouponApiService:
    def __init__(self, client: RestClient):
        self.coupon = CouponOperation(client)

    @allure.step("API 取得我的折扣券")
    def get_my_coupons_and_verify(self, token: AuthToken) -> list[UserCoupon]:
        status, body = self.coupon.get_my_coupon(token)
        assert status == 200, f"API 取得折扣券失敗，status={status}"
        assert body is not None, "API 折扣券回應為空"
        return body.data

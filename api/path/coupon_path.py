"""/coupon/* API"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class CouponPath:
    def __init__(self, client: RestClient):
        self.client = client

    def get_read_my_coupon(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/coupon/my", headers=with_auth(headers, token))

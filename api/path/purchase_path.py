"""/purchase/* API（只有查詢，沒有任何購買相關的 Path）"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class PurchasePath:
    def __init__(self, client: RestClient):
        self.client = client

    def get_read_my_purchase_record(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/purchase/myPurchaseRecord", headers=with_auth(headers, token))

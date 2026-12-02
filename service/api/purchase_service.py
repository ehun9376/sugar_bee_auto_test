import allure

from api.model.user_model import AuthToken
from api.operation.purchase_operation import PurchaseOperation
from core.rest_client import RestClient


class PurchaseApiService:
    def __init__(self, client: RestClient):
        self.purchase = PurchaseOperation(client)

    @allure.step("API 取得購買記錄筆數")
    def get_my_purchase_count_and_verify(self, token: AuthToken) -> int:
        status, body = self.purchase.get_my_purchase_record(token)
        assert status == 200, f"API 取得購買記錄失敗，status={status}"
        assert body is not None, "API 購買記錄回應為空"
        assert body.count == len(body.purchases), "購買記錄 count 與 purchases 筆數不一致"
        return body.count

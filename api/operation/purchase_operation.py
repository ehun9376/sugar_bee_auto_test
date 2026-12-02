from api.model.purchase_model import PurchaseRecordResponse
from api.model.user_model import AuthToken
from api.path.purchase_path import PurchasePath
from core.rest_client import RestClient


class PurchaseOperation:
    def __init__(self, client: RestClient):
        self.path = PurchasePath(client)

    def get_my_purchase_record(self, token: AuthToken) -> tuple[int, PurchaseRecordResponse | None]:
        res = self.path.get_read_my_purchase_record(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, PurchaseRecordResponse.model_validate(res.json())

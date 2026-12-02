from pydantic import BaseModel


class PurchaseRecordResponse(BaseModel):
    message: str
    purchases: list[dict]
    count: int

import uuid
from datetime import datetime


def unique_name(prefix: str) -> str:
    """測試資料名稱：prefix_時間_uuid 前 8 碼，避免依名稱清理時誤刪"""
    return f"{prefix}_{datetime.now():%Y%m%d%H%M%S}_{uuid.uuid4().hex[:8]}"

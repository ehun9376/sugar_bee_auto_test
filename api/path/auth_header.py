def with_auth(headers: dict, token: str | None) -> dict:
    """加上 Bearer token；token 為 None 時不帶 Authorization（測未授權存取用）"""
    if token is None:
        return dict(headers)
    return {**headers, "Authorization": f"Bearer {token}"}

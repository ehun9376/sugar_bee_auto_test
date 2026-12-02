from pydantic import BaseModel, ConfigDict, Field


class CorsPreflight(BaseModel):
    status: int
    allow_origin: str | None
    allow_credentials: str | None


class TokenClaims(BaseModel):
    """JWT payload（只解碼、不驗簽）；email 不放進 repr，避免出現在報告"""
    model_config = ConfigDict(populate_by_name=True, extra="allow")

    alg: str
    user_id: int = Field(alias="userId")
    iat: int
    exp: int | None = None
    email: str | None = Field(default=None, repr=False)

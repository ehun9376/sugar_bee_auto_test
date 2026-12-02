from pydantic import BaseModel, ConfigDict, Field


class InteractionQuota(BaseModel):
    """每日互動（喜歡）額度"""
    model_config = ConfigDict(populate_by_name=True)

    is_unlimited: bool = Field(alias="isUnlimited")
    daily_limit: int = Field(alias="dailyLimit")
    used: int
    remaining: int
    extra_purchased: int = Field(alias="extraPurchased")
    reason: str


class InteractionQuotaResponse(BaseModel):
    success: bool
    data: InteractionQuota


class HoneyStatus(BaseModel):
    """/honey/me 的 data（只取測試用得到的欄位）"""
    model_config = ConfigDict(populate_by_name=True)

    id: int
    honey_balance: int = Field(alias="honeyBalance")
    total_honey_earned: int = Field(default=0, alias="totalHoneyEarned")
    honey_level: int = Field(alias="honeyLevel")


class HoneyStatusResponse(BaseModel):
    success: bool
    data: HoneyStatus


class HoneyTransaction(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    amount: int
    reason: str
    source: str
    created_at: str = Field(default="", alias="createdAt")


class HoneyTransactionsResponse(BaseModel):
    success: bool
    data: list[HoneyTransaction]
    total: int


class HoneySummary(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    month_earned: int = Field(alias="monthEarned")
    month_spent_abs: int = Field(alias="monthSpentAbs")
    month_start: str = Field(default="", alias="monthStart")


class HoneySummaryResponse(BaseModel):
    success: bool
    data: HoneySummary


class LeaderboardEntry(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    rank: int
    user_id: int = Field(alias="userId")
    nickname: str
    honey_level: int = Field(alias="honeyLevel")
    honey: int
    is_current_user: bool = Field(alias="isCurrentUser")


class LeaderboardResponse(BaseModel):
    success: bool
    leaderboard: list[LeaderboardEntry]


class HoneyPack(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    sku: str
    name: str
    price_twd: int = Field(alias="priceTwd")
    total_honey: int = Field(alias="totalHoney")


class HoneyPacksData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    is_first_purchase: bool = Field(alias="isFirstPurchase")
    packs: list[HoneyPack]


class HoneyPacksResponse(BaseModel):
    success: bool
    data: HoneyPacksData


class WheelStatus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    free_available: bool = Field(alias="freeAvailable")
    respin_cost: int = Field(alias="respinCost")
    honey_balance: int = Field(alias="honeyBalance")


class WheelStatusResponse(BaseModel):
    success: bool
    data: WheelStatus

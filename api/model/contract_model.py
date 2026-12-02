"""會員 API 回應合約：前端畫面依賴的欄位與型別（strict：型別不能隱式轉換；允許多出新欄位）。
可為 null 的欄位依正式站實際資料標註；新增 API 合約時在 CONTRACTS 登記。
"""
from pydantic import BaseModel, ConfigDict, Field


class _Strict(BaseModel):
    model_config = ConfigDict(strict=True, extra="allow", populate_by_name=True)


# ---- /user/me ----
class UserImgContract(_Strict):
    url: str
    order: int


class UserMeContract(_Strict):
    id: int
    name: str
    birthday: str
    gender: str
    status: int
    is_active: int = Field(alias="isActive")
    description_data: dict = Field(alias="descriptionData")
    introduction_data: dict = Field(alias="introductionData")
    my_referral_code: str | None = Field(alias="myReferralCode")
    user_img: list[UserImgContract] = Field(alias="userImg")


class MeContract(_Strict):
    message: str
    user: UserMeContract


# ---- /honey/* ----
class HoneyMeDataContract(_Strict):
    id: int
    honey_balance: int = Field(alias="honeyBalance")
    total_honey_earned: int = Field(alias="totalHoneyEarned")
    honey_level: int = Field(alias="honeyLevel")
    login_streak: int = Field(alias="loginStreak")
    today_combo_status: dict = Field(alias="todayComboStatus")


class HoneyMeContract(_Strict):
    success: bool
    data: HoneyMeDataContract


class HoneyTransactionContract(_Strict):
    id: int
    amount: int
    reason: str
    source: str
    created_at: str = Field(alias="createdAt")


class HoneyTransactionsContract(_Strict):
    success: bool
    data: list[HoneyTransactionContract]
    total: int
    page: int
    page_size: int = Field(alias="pageSize")


class HoneySummaryDataContract(_Strict):
    month_earned: int = Field(alias="monthEarned")
    month_spent: int = Field(alias="monthSpent")
    month_spent_abs: int = Field(alias="monthSpentAbs")
    month_start: str = Field(alias="monthStart")


class HoneySummaryContract(_Strict):
    success: bool
    data: HoneySummaryDataContract


class LeaderboardEntryContract(_Strict):
    rank: int
    user_id: int = Field(alias="userId")
    nickname: str
    honey_level: int = Field(alias="honeyLevel")
    honey: int
    is_current_user: bool = Field(alias="isCurrentUser")


class LeaderboardContract(_Strict):
    success: bool
    leaderboard: list[LeaderboardEntryContract]


class InteractionQuotaDataContract(_Strict):
    is_unlimited: bool = Field(alias="isUnlimited")
    daily_limit: int = Field(alias="dailyLimit")
    used: int
    remaining: int
    extra_purchased: int = Field(alias="extraPurchased")
    reason: str


class InteractionQuotaContract(_Strict):
    success: bool
    data: InteractionQuotaDataContract


class WheelPrizeContract(_Strict):
    id: str
    type: str


class WheelTierContract(_Strict):
    tier: str
    probability: int | float


class WheelDataContract(_Strict):
    free_available: bool = Field(alias="freeAvailable")
    respin_cost: int = Field(alias="respinCost")
    honey_balance: int = Field(alias="honeyBalance")
    prizes: list[WheelPrizeContract]
    tiers: list[WheelTierContract]


class WheelContract(_Strict):
    success: bool
    data: WheelDataContract


class HoneyPackContract(_Strict):
    sku: str
    name: str
    price_twd: int = Field(alias="priceTwd")
    total_honey: int = Field(alias="totalHoney")
    tag: str | None


class HoneyPacksDataContract(_Strict):
    is_first_purchase: bool = Field(alias="isFirstPurchase")
    packs: list[HoneyPackContract]


class HoneyPacksContract(_Strict):
    success: bool
    data: HoneyPacksDataContract


# ---- /match/* ----
class CandidateContract(_Strict):
    id: int
    name: str
    age: int
    gender: str
    is_vip: int = Field(alias="isVip")
    last_online_time: str = Field(alias="lastOnlineTime")
    description_data: dict = Field(alias="descriptionData")
    user_img: list = Field(alias="userImg")


class CandidatesContract(_Strict):
    candidates: list[CandidateContract]


class LikedUserContract(_Strict):
    id: int
    name: str
    age: int
    liked_at: str = Field(alias="likedAt")
    user_img: list = Field(alias="userImg")


class LikesSentContract(_Strict):
    success: bool
    data: list[LikedUserContract]


# ---- /post/otherswish ----
class WishContract(_Strict):
    id: int
    user_id: int = Field(alias="userId")
    title: str
    content: str
    region: str | None
    created_at: str = Field(alias="createdAt")
    my_wish_user_id: dict = Field(alias="myWishUserId")


class OthersWishContract(_Strict):
    wishes: list[WishContract]
    count: int


# ---- /daily-question/recent ----
class DailyQuestionContract(_Strict):
    id: int
    content: str
    category: str
    scheduled_at: str = Field(alias="scheduledAt")


class MyAnswerContract(_Strict):
    id: int
    content: str
    visibility: str


class DailyQuestionItemContract(_Strict):
    question: DailyQuestionContract
    answer_count: int = Field(alias="answerCount")
    my_answer: MyAnswerContract | None = Field(alias="myAnswer")


class RecentDailyQuestionContract(_Strict):
    message: str
    items: list[DailyQuestionItemContract]


# ---- /coupon/my ----
class CouponContract(_Strict):
    code: str
    discount_type: str = Field(alias="discountType")
    discount_value: str = Field(alias="discountValue")
    campaign_name: str = Field(alias="campaignName")
    valid_from: str = Field(alias="validFrom")
    valid_until: str = Field(alias="validUntil")


class UserCouponContract(_Strict):
    user_coupon_id: int = Field(alias="userCouponId")
    status: str
    coupon: CouponContract


class MyCouponContract(_Strict):
    message: str
    data: list[UserCouponContract]

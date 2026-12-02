from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    """帳密設 repr=False：傳進 @allure.step 時報告與 log 不會出現帳號密碼"""
    email: str = Field(repr=False)
    password: str = Field(repr=False)


class AuthToken(BaseModel):
    """登入後的 jwtToken；repr=False，傳進 @allure.step 時不會出現在報告"""
    value: str = Field(repr=False)


class DailyLoginReward(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    already_claimed: bool
    honey_added: int = 0


class LoginResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    message: str
    user_id: int = Field(alias="userId")
    daily_login: DailyLoginReward | None = None
    email: str = Field(repr=False)
    jwt_token: str = Field(alias="jwtToken", repr=False)


class UserProfile(BaseModel):
    """/user/me 回傳的 user（只取測試用得到的欄位）"""
    model_config = ConfigDict(populate_by_name=True)

    id: int
    name: str
    introduction_data: dict = Field(alias="introductionData", repr=False)
    description_data: dict = Field(alias="descriptionData", repr=False)
    my_referral_code: str | None = Field(default=None, alias="myReferralCode")
    user_img: list[dict] = Field(default_factory=list, alias="userImg", repr=False)

    @property
    def introduction(self) -> str:
        return self.introduction_data.get("introduction", "")


class MeResponse(BaseModel):
    message: str
    user: UserProfile


class UpdateMeRequest(BaseModel):
    """PUT /user/me：introductionData / descriptionData 會整包覆蓋，沒帶到的欄位會被清掉"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    introduction_data: dict = Field(alias="introductionData", repr=False)
    description_data: dict | None = Field(default=None, alias="descriptionData", repr=False)


class MessageResponse(BaseModel):
    message: str


class ReferralStats(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    total: int
    active_female: int = Field(alias="activeFemale")
    paying_male: int = Field(alias="payingMale")


class ReferralData(BaseModel):
    """注意：目前 API 的 myReferralCode / shareLink 回傳 null，推薦碼要從 /user/me 取"""
    model_config = ConfigDict(populate_by_name=True)

    my_referral_code: str | None = Field(default=None, alias="myReferralCode")
    user_img: list[dict] = Field(default_factory=list, alias="userImg", repr=False)
    stats: ReferralStats


class ReferralResponse(BaseModel):
    success: bool
    data: ReferralData


class BlacklistPagination(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    total_records: int = Field(alias="totalRecords")


class BlacklistResponse(BaseModel):
    message: str
    userblacklist: list[dict]
    pagination: BlacklistPagination


class ViewHistoryResponse(BaseModel):
    """/user/othersViewHistory（免費會員 viewHistory 會是空的，要花蜂蜜解鎖才看得到是誰）"""
    model_config = ConfigDict(populate_by_name=True)

    message: str
    count: int
    reply_count: int = Field(alias="replyCount")
    view_history: list[dict] = Field(alias="viewHistory")
    tier: str


class UpdatePasswordRequest(BaseModel):
    """密碼欄位 repr=False，不會出現在 allure 報告與 log"""
    model_config = ConfigDict(populate_by_name=True)

    old_password: str = Field(alias="oldPassword", repr=False)
    new_password: str = Field(alias="newPassword", repr=False)


class EmailNotificationPreference(BaseModel):
    """PUT /user/email-notification-preference 的 request / response（後端沒有對應的 GET）"""
    model_config = ConfigDict(populate_by_name=True)

    is_allow: bool = Field(alias="isAllowSendEmailNotification")

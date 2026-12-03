from api.model.user_model import (AuthToken, BlacklistResponse, EmailNotificationPreference, LoginRequest, LoginResponse, MeResponse,
                                  MessageResponse, ReferralResponse, UpdateMeRequest, UpdatePasswordRequest,
                                  ViewHistoryResponse)
from api.path.user_path import UserPath
from core.rest_client import RestClient


class UserOperation:
    def __init__(self, client: RestClient):
        self.path = UserPath(client)

    def login(self, request: LoginRequest) -> tuple[int, LoginResponse | None]:
        """回傳 (status_code, 成功時的 LoginResponse)"""
        headers = {"Content-Type": "application/json"}
        res = self.path.post_login_user(headers, request.model_dump())
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, LoginResponse.model_validate(res.json())

    def get_me(self, token: AuthToken) -> tuple[int, MeResponse | None]:
        res = self.path.get_read_user_me(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, MeResponse.model_validate(res.json())

    def update_me(self, token: AuthToken, request: UpdateMeRequest) -> tuple[int, MessageResponse | None]:
        headers = {"Content-Type": "application/json"}
        res = self.path.put_update_user_me(token.value, headers, request.model_dump(by_alias=True, exclude_none=True))
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, MessageResponse.model_validate(res.json())

    def get_my_referral(self, token: AuthToken) -> tuple[int, ReferralResponse | None]:
        res = self.path.get_read_my_referral(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, ReferralResponse.model_validate(res.json())

    def get_my_blacklist(self, token: AuthToken) -> tuple[int, BlacklistResponse | None]:
        res = self.path.get_read_my_blacklist(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, BlacklistResponse.model_validate(res.json())

    def get_others_view_history(self, token: AuthToken) -> tuple[int, ViewHistoryResponse | None]:
        res = self.path.get_read_others_view_history(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, ViewHistoryResponse.model_validate(res.json())

    def update_password(self, token: AuthToken, request: UpdatePasswordRequest) -> tuple[int, MessageResponse | None]:
        headers = {"Content-Type": "application/json"}
        res = self.path.put_update_user_password(token.value, headers, request.model_dump(by_alias=True))
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, MessageResponse.model_validate(res.json())

    def update_email_notification(self, token: AuthToken,
                                  request: EmailNotificationPreference) -> tuple[int, EmailNotificationPreference | None]:
        headers = {"Content-Type": "application/json"}
        res = self.path.put_update_email_notification_preference(token.value, headers, request.model_dump(by_alias=True))
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, EmailNotificationPreference.model_validate(res.json())

    def update_me_with_status(self, token: AuthToken, request: UpdateMeRequest) -> tuple[int, str]:
        """成功或失敗都回傳 (status_code, message)，給驗證錯誤的測試用"""
        headers = {"Content-Type": "application/json"}
        res = self.path.put_update_user_me(token.value, headers, request.model_dump(by_alias=True, exclude_none=True))
        try:
            message = MessageResponse.model_validate(res.json()).message
        except ValueError:
            message = res.text[:200]
        return res.status_code, message

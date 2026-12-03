import time

import allure

from api.model.user_model import (AuthToken, EmailNotificationPreference, LoginRequest, ReferralStats, UpdateMeRequest, UpdatePasswordRequest,
                                  UserProfile,
                                  ViewHistoryResponse)
from api.operation.user_operation import UserOperation
from core.rest_client import RestClient


class UserApiService:
    def __init__(self, client: RestClient):
        self.user = UserOperation(client)

    @allure.step("API 以 Email 登入")
    def login_with_email_and_verify(self, account: LoginRequest) -> AuthToken:
        """回傳 jwtToken（前端存在 localStorage 的 userToken）"""
        status, body = self.user.login(account)
        assert status == 200, f"API 登入失敗，status={status}"
        assert body and body.jwt_token, "API 登入回應沒有 jwtToken"
        return AuthToken(value=body.jwt_token)

    @allure.step("API 取得自己的個人資料")
    def get_my_profile_and_verify(self, token: AuthToken) -> UserProfile:
        status, body = self.user.get_me(token)
        assert status == 200, f"API 取得個人資料失敗，status={status}"
        assert body and body.user.id, "API 個人資料沒有 user id"
        return body.user

    @allure.step("API 還原自己的暱稱、自我介紹與外型資訊")
    def restore_my_profile_and_verify(self, token: AuthToken, original: UserProfile) -> None:
        request = UpdateMeRequest(name=original.name, introduction_data=original.introduction_data,
                                  description_data=original.description_data)
        status, body = self.user.update_me(token, request)
        assert status == 200, f"API 更新個人資料失敗，status={status}"
        current = self.get_my_profile_and_verify(token)
        assert current.name == original.name, "還原後暱稱不一致"
        assert current.introduction_data == original.introduction_data, "還原後 introductionData 不一致"
        assert current.description_data == original.description_data, "還原後 descriptionData 不一致"

    @allure.step("API 取得自己的推薦戰績")
    def get_my_referral_stats_and_verify(self, token: AuthToken) -> ReferralStats:
        status, body = self.user.get_my_referral(token)
        assert status == 200, f"API 取得推薦資料失敗，status={status}"
        assert body and body.success, "API 推薦資料回應 success 不為 true"
        return body.data.stats

    @allure.step("API 取得自己的封鎖名單筆數")
    def get_my_blacklist_count_and_verify(self, token: AuthToken) -> int:
        status, body = self.user.get_my_blacklist(token)
        assert status == 200, f"API 取得封鎖名單失敗，status={status}"
        assert body is not None, "API 封鎖名單回應為空"
        return body.pagination.total_records

    @allure.step("API 取得誰看過我的統計")
    def get_view_history_summary_and_verify(self, token: AuthToken) -> ViewHistoryResponse:
        status, body = self.user.get_others_view_history(token)
        assert status == 200, f"API 取得瀏覽紀錄失敗，status={status}"
        assert body is not None, "API 瀏覽紀錄回應為空"
        assert body.count >= 0 and body.reply_count >= 0, "瀏覽 / 回覆人數不應為負數"
        return body

    @allure.step("API 以錯誤的密碼登入應被拒絕")
    def login_rejected_and_verify(self, account: LoginRequest) -> int:
        """回傳 status code（應不是 200）"""
        status, _ = self.user.login(account)
        assert status != 200, "密碼已更換，舊密碼卻仍能登入"
        return status

    @allure.step("API 把密碼改回原本的密碼")
    def restore_password_and_verify(self, original: LoginRequest, temp: LoginRequest, retries: int = 3) -> None:
        """臨時密碼能登入就改回原密碼（失敗重試）；最後一定確認原密碼能登入。
        若最後仍失敗，密碼可能停在「原密碼 + 臨時後綴」，需手動改回。"""
        status, body = self.user.login(temp)
        if status == 200 and body:
            token = AuthToken(value=body.jwt_token)
            request = UpdatePasswordRequest(old_password=temp.password, new_password=original.password)
            for _ in range(retries):
                update_status, _ = self.user.update_password(token, request)
                if update_status == 200:
                    break
                time.sleep(2)
        final_status, _ = self.user.login(original)
        assert final_status == 200, \
            "密碼沒有改回原本的密碼！目前密碼可能是「config/token.json 的密碼 + 臨時後綴」，請手動改回"

    @allure.step("API 設定電子郵件通知為 {allow}")
    def set_email_notification_and_verify(self, token: AuthToken, allow: bool) -> bool:
        status, body = self.user.update_email_notification(token, EmailNotificationPreference(is_allow=allow))
        assert status == 200, f"API 設定電子郵件通知失敗，status={status}"
        assert body and body.is_allow == allow, "API 電子郵件通知設定沒有生效"
        return body.is_allow

    @allure.step("API 取得自己的照片數量")
    def get_my_photo_count_and_verify(self, token: AuthToken) -> int:
        return len(self.get_my_profile_and_verify(token).user_img)

    @allure.step("API 照片數量應為 {expected}")
    def get_my_photo_count_is_and_verify(self, token: AuthToken, expected: int) -> int:
        count = self.get_my_photo_count_and_verify(token)
        assert count == expected, f"照片數量應為 {expected}，實際 {count}"
        return count

    @allure.step("API 當天再登入一次，每日登入獎勵不應重複發放")
    def login_again_without_duplicate_reward_and_verify(self, account: LoginRequest) -> bool:
        """回傳 already_claimed"""
        status, body = self.user.login(account)
        assert status == 200 and body, f"API 登入失敗，status={status}"
        assert body.daily_login is not None, "登入回應沒有 daily_login"
        assert body.daily_login.already_claimed, "當天已登入過，already_claimed 應為 true"
        assert body.daily_login.honey_added == 0, f"重複登入不應再加蜂蜜，實際加了 {body.daily_login.honey_added}"
        return body.daily_login.already_claimed

    @allure.step("API 把 {field} 改成 {length} 字，後端應{expectation}")
    def update_my_profile_field_length_and_verify(self, token: AuthToken, original: UserProfile, field: str,
                                                  length: int, accepted: bool, expectation: str = "") -> int:
        """field 為 name 或 introductionData 裡的欄位名稱；回傳 status code。
        accepted=True：應接受且完整存入；accepted=False：應回 400 且資料不變"""
        value = ("test_" + "長" * length)[:length]
        if field == "name":
            request = UpdateMeRequest(name=value, introduction_data=original.introduction_data,
                                      description_data=original.description_data)
        else:
            request = UpdateMeRequest(name=original.name, introduction_data={**original.introduction_data, field: value},
                                      description_data=original.description_data)
        status, message = self.user.update_me_with_status(token, request)
        current = self.get_my_profile_and_verify(token)
        stored = current.name if field == "name" else current.introduction_data.get(field, "")
        if accepted:
            assert status == 200, f"{field} {length} 字應被接受，實際 {status}：{message}"
            assert len(stored) == length, f"{field} 應完整存入 {length} 字，實際存了 {len(stored)} 字"
        else:
            before = original.name if field == "name" else original.introduction_data.get(field, "")
            assert status == 400, f"{field} {length} 字應被後端拒絕（400），實際 {status}，存了 {len(stored)} 字"
            assert stored == before, f"{field} 被拒絕後資料不應改變"
        return status

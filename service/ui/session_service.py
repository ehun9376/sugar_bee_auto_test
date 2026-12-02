import allure

from page_object.operator.common_operator import CommonOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class SessionService:
    """登入狀態的處理（API 錯誤由 fixture 在瀏覽器端模擬，不影響真實 token）"""

    def __init__(self, driver: PlaywrightDriver):
        self.common = CommonOperator(driver)
        self.home = MemberHomeOperator(driver)

    @allure.step("UI 開啟 {member_home_path} 時 API 回認證錯誤，應被登出到 {login_path} 並保留偏好設定")
    def open_member_page_with_auth_error_and_verify(self, member_home_path: str, login_path: str,
                                                    preserved: dict) -> None:
        self.common.open(member_home_path)
        assert self.common.is_url_match(f"{login_path}\\?logout=", timeout=20_000), \
            f"API 回認證錯誤後應導到 {login_path}?logout=…，目前網址 {self.common.get_current_url()}"
        assert not self.common.get_user_token(), "被登出後 userToken 應被清除"
        for key, value in preserved.items():
            actual = self.common.get_stored_value(key)
            assert actual == value, f"登出時應保留 {key}={value}，實際為 {actual}"

    @allure.step("UI 開啟 {member_home_path} 時 API 斷線一次，應自動重試並維持登入")
    def open_member_page_with_network_glitch_and_verify(self, member_home_path: str) -> None:
        self.common.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "斷線一次後首頁沒有正常載入"
        assert self.common.is_url_match(f"{member_home_path}(\\?|$)"), \
            f"斷線一次不應被登出，目前網址 {self.common.get_current_url()}"
        assert self.common.get_user_token(), "斷線一次不應清除 userToken"

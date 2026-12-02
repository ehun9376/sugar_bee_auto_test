import allure

from page_object.operator.common_operator import CommonOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class RouteGuardService:
    def __init__(self, driver: PlaywrightDriver):
        self.common = CommonOperator(driver)

    @allure.step("UI 未登入開啟會員頁 {member_path}，應導回 {login_path}")
    def open_member_page_without_login_and_verify(self, member_path: str, login_path: str) -> None:
        self.common.open(member_path)
        assert self.common.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), \
            f"未登入開啟 {member_path} 沒有被導回登入頁"

    @allure.step("UI 帶無效 token 開啟會員頁 {member_path}，應被登出並導回 {login_path}")
    def open_member_page_with_invalid_token_and_verify(self, member_path: str, login_path: str) -> None:
        self.common.open(member_path)
        assert self.common.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), \
            f"無效 token 開啟 {member_path} 沒有被導回登入頁"
        assert not self.common.get_user_token(), "被登出後 userToken 沒有清掉"

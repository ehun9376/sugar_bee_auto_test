import allure

from page_object.operator.member_header_operator import MemberHeaderOperator
from page_object.operator.match_operator import MatchOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class MemberHeaderService:
    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.header = MemberHeaderOperator(driver)

    @allure.step("UI 開啟頭像選單，應顯示暱稱與目前方案「{plan_status}」")
    def open_avatar_menu_and_verify(self, member_home_path: str, name: str, plan_status: str) -> None:
        self._open_home_loaded(member_home_path)
        self.header.click_avatar()
        assert self.header.is_menu_name_visible(name), "頭像選單沒有顯示自己的暱稱"
        assert self.header.is_menu_plan_status_visible(plan_status), f"頭像選單目前方案應為「{plan_status}」"

    @allure.step("UI 從頭像選單點「{label}」，應導到 {target_path}")
    def open_page_from_avatar_menu_and_verify(self, member_home_path: str, label: str, target_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.header.click_avatar()
        assert self.header.is_menu_item_visible(label), f"頭像選單沒有「{label}」"
        self.header.click_menu_item(label)
        assert self.header.is_url_match(f"{target_path}(\\?|$)"), \
            f"點「{label}」沒有導到 {target_path}，目前網址 {self.header.get_current_url()}"

    @allure.step("UI 點右上角通知鈴鐺，應導到 {notify_path}")
    def open_notify_from_bell_and_verify(self, member_home_path: str, notify_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.header.click_bell()
        assert self.header.is_url_match(f"{notify_path}(\\?|$)"), \
            f"點鈴鐺沒有導到 {notify_path}，目前網址 {self.header.get_current_url()}"

    @allure.step("UI 點首頁的蜂蜜浮動按鈕，應導到 {honey_path}")
    def open_honey_from_floating_button_and_verify(self, member_home_path: str, honey_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.header.click_honey_floating_button()
        assert self.header.is_url_match(f"{honey_path}(\\?|$)"), \
            f"點蜂蜜浮動按鈕沒有導到 {honey_path}，目前網址 {self.header.get_current_url()}"

    @allure.step("UI 從頭像選單登出，應回到 {login_path} 並清除 token")
    def logout_from_avatar_menu_and_verify(self, member_home_path: str, login_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.header.click_avatar()
        self.header.click_menu_item("登出")
        assert self.header.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), \
            f"登出後沒有回到登入頁，目前網址 {self.header.get_current_url()}"
        assert not self.header.get_user_token(), "登出後 localStorage 仍有 userToken"

    def _open_home_loaded(self, member_home_path: str) -> None:
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

    @allure.step("UI 登出後按上一頁，不應回到會員區")
    def go_back_after_logout_and_verify(self, member_home_path: str, login_path: str) -> None:
        self.logout_from_avatar_menu_and_verify(member_home_path, login_path)
        self.header.go_back()
        assert self.header.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), \
            f"登出後按上一頁應停在 / 導回登入頁，目前網址 {self.header.get_current_url()}"
        assert not self.header.get_user_token(), "登出後按上一頁，userToken 不應出現"

    @allure.step("UI 在分頁 A 登出後，分頁 B 的下一個動作應被導回登入頁")
    def logout_in_one_tab_and_verify_other_tab(self, member_home_path: str, login_path: str, match_path: str,
                                               other_tab: PlaywrightDriver) -> None:
        other = MatchOperator(other_tab)
        other.open(match_path)
        assert other.is_tab_visible("我喜歡的"), "分頁 B 沒有開啟配對頁"
        self.logout_from_avatar_menu_and_verify(member_home_path, login_path)
        other.click_tab("我喜歡的")
        assert other.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), \
            f"分頁 A 已登出，分頁 B 的下一個動作應被導回登入頁，目前網址 {other.get_current_url()}"

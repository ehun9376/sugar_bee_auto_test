import allure

from api.model.match_model import MatchUser
from page_object.operator.match_operator import MatchOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver

MATCH_TABS = ("探索", "配對", "喜歡我的", "我喜歡的")


class MatchService:
    def __init__(self, driver: PlaywrightDriver):
        self.match = MatchOperator(driver)
        self.home = MemberHomeOperator(driver)
        self.nav = MemberNavOperator(driver)

    @allure.step("UI 從會員首頁點導覽列「配對」進入 {match_path}")
    def open_match_page_from_nav_and_verify(self, member_home_path: str, match_path: str) -> str:
        """回傳目前候選人名字"""
        self._open_member_home(member_home_path)
        self.nav.click_match_nav()
        assert self.match.is_url_match(f"{match_path}(\\?|$)"), f"沒有進入 {match_path}，目前網址 {self.match.get_current_url()}"
        for tab_name in MATCH_TABS:
            assert self.match.is_tab_visible(tab_name), f"「{tab_name}」分頁沒有出現"
        return self._verify_candidate_shown()

    @allure.step("UI 在配對頁切換到「{tab_name}」分頁，應導到 {tab_path}")
    def switch_match_tab_and_verify(self, match_path: str, tab_name: str, tab_path: str) -> None:
        self.match.open(match_path)
        assert self.match.is_tab_visible(tab_name), f"「{tab_name}」分頁沒有出現"
        self.match.click_tab(tab_name)
        assert self.match.is_url_match(f"{tab_path}(\\?|$)"), f"點「{tab_name}」沒有導到 {tab_path}"

    @allure.step("UI 在配對頁略過目前候選人")
    def skip_candidate_and_verify(self, match_path: str) -> str:
        """回傳被略過的候選人名字"""
        self.match.open(match_path)
        name = self._verify_candidate_shown()
        self.match.click_skip()
        assert self.match.is_top_candidate_changed(name), f"略過「{name}」後卡片沒有換下一張"
        return name

    @allure.step("UI 在配對頁喜歡目前候選人，並在「我喜歡的」看到對方")
    def like_candidate_and_verify(self, match_path: str) -> str:
        """回傳被喜歡的候選人名字（會消耗 1 次每日額度）"""
        self.match.open(match_path)
        name = self._verify_candidate_shown()
        self.match.click_like()
        assert not self.match.is_quota_exhausted_visible(), "按喜歡卻跳出額度用完選單"
        assert self.match.is_top_candidate_changed(name), f"喜歡「{name}」後卡片沒有換下一張"
        self.match.click_tab("我喜歡的")
        assert self.match.is_liked_user_visible(name), f"「我喜歡的」名單沒有出現「{name}」"
        return name

    @allure.step("UI 額度用完時按喜歡，應跳出額度用完選單且不換卡")
    def like_candidate_when_quota_exhausted_and_verify(self, match_path: str) -> None:
        self.match.open(match_path)
        name = self._verify_candidate_shown()
        self.match.click_like()
        assert self.match.is_quota_exhausted_visible(), "額度用完按喜歡，沒有跳出額度用完選單"
        # 只點「繼續瀏覽」，選單上的蜂蜜補次數 / 升級 VIP 都不碰
        self.match.click_quota_exhausted_continue()
        assert self.match.is_quota_exhausted_hidden(), "點「繼續瀏覽」後額度用完選單沒有關閉"
        assert self.match.get_top_candidate_name() == name, "額度用完時卡片不應該換下一張"

    @allure.step("UI 開啟「我喜歡的」，名單與年齡應與 API 一致（不點進個人頁）")
    def open_likes_sent_and_verify(self, likes_sent_path: str, users: list[MatchUser]) -> int:
        """回傳比對的人數"""
        self.match.open(likes_sent_path)
        for user in users:
            assert self.match.is_liked_user_visible(user.name), f"「我喜歡的」沒有「{user.name}」"
            assert self.match.is_liked_user_age_visible(user.name, user.age), f"「{user.name}」年齡應為 {user.age}"
        return len(users)

    @allure.step("UI 開啟「配對」列表，配對人數 {count} 應與空狀態一致")
    def open_matches_list_and_verify(self, matches_path: str, count: int) -> None:
        self.match.open(matches_path)
        if count == 0:
            assert self.match.is_matches_empty_visible(), "沒有配對時應顯示「還沒有配對」"
        else:
            assert self.match.is_matches_empty_hidden(), f"有 {count} 個配對時不應顯示「還沒有配對」"

    @allure.step("UI 開啟「喜歡我的」列表，人數 {count} 應與空狀態一致")
    def open_liked_me_and_verify(self, liked_me_path: str, count: int) -> None:
        self.match.open(liked_me_path)
        if count == 0:
            assert self.match.is_liked_me_empty_visible(), "沒有人喜歡時應顯示「還沒有人喜歡你」"
        else:
            assert self.match.is_liked_me_empty_hidden(), f"有 {count} 人喜歡時不應顯示「還沒有人喜歡你」"

    def _open_member_home(self, member_home_path: str) -> None:
        """導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目，所以先等候選人卡片出現"""
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

    def _verify_candidate_shown(self) -> str:
        assert self.match.is_top_candidate_visible(), "探索頁沒有候選人卡片"
        assert self.match.is_skip_button_visible(), "略過按鈕沒有出現"
        assert self.match.is_like_button_visible(), "喜歡按鈕沒有出現"
        name = self.match.get_top_candidate_name()
        assert name, "候選人名字是空的"
        return name

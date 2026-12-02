import re

import allure

from api.model.user_model import ViewHistoryResponse
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class MemberHomeService:
    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.nav = MemberNavOperator(driver)

    @allure.step("UI 已登入開啟會員首頁 {member_home_path}")
    def open_member_home_and_verify(self, member_home_path: str) -> None:
        self.home.open(member_home_path)
        assert self.home.is_url_match(f"{member_home_path}(\\?|$)"), "已登入卻沒有停在會員首頁"
        assert self.home.is_recommend_tab_visible(), "「推薦」分頁沒有出現"
        assert self.home.is_visitors_tab_visible(), "「誰看過我」分頁沒有出現"
        assert self.home.is_nearby_tab_visible(), "「誰在附近」分頁沒有出現"
        assert self.home.is_candidate_card_visible(), "推薦列表沒有任何候選人卡片"

    @allure.step("UI 在會員首頁切到「誰看過我」，人數應與 API 一致")
    def open_visitors_tab_and_verify(self, member_home_path: str, expected: ViewHistoryResponse) -> None:
        self._open_home_loaded(member_home_path)
        self.home.click_visitors_tab()
        assert self.home.is_visitor_count_visible(), "「誰看過我」沒有顯示人數"
        visitors = self.home.get_visitor_count_text()
        assert visitors == f"👀 {expected.count} 位看過你", f"看過你的人數應為 {expected.count}，畫面為 {visitors}"
        replies = self.home.get_reply_count_text()
        assert replies == f"💬 {expected.reply_count} 位回了你", f"回了你的人數應為 {expected.reply_count}，畫面為 {replies}"
        if expected.count == 0:
            assert self.home.is_visitors_empty_message_visible(), "0 人看過時應顯示「還沒有人瀏覽你的個人資料」"
        else:
            assert self.home.is_visitors_empty_message_hidden(), "有人看過時不應顯示「還沒有人瀏覽你的個人資料」"

    @allure.step("UI 沒有定位權限時切到「誰在附近」，應提示需要定位權限")
    def open_nearby_tab_without_location_and_verify(self, member_home_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.home.click_nearby_tab()
        assert self.home.is_nearby_permission_title_visible(), "沒有定位權限時應顯示「需要定位權限」"

    @allure.step("UI 有定位權限時切到「誰在附近」，前 {check_count} 位應依距離由近到遠排列")
    def open_nearby_tab_with_location_and_verify(self, member_home_path: str, check_count: int,
                                                 expect_vip_locked: bool) -> list[int]:
        """回傳前 check_count 位的距離（公里）"""
        self._open_home_loaded(member_home_path)
        self.home.click_nearby_tab()
        distances = []
        for i in range(1, check_count + 1):
            assert self.home.is_nearby_distance_visible(i), f"附近的人不足 {check_count} 位（只有 {i - 1} 位）"
            text = self.home.get_nearby_distance_text(i)
            matched = re.fullmatch(r"距離 (\d+)公里", text)
            assert matched, f"第 {i} 位距離格式不對：{text}"
            distances.append(int(matched.group(1)))
        assert distances == sorted(distances), f"附近的人沒有依距離排序：{distances}"
        if expect_vip_locked:
            assert self.home.is_nearby_vip_lock_visible(), "免費會員看附近的人應顯示「VIP 會員限定」"
        return distances

    @allure.step("UI 點首頁黑卡 banner，應導到 {black_card_path}（不購買）")
    def open_black_card_from_banner_and_verify(self, member_home_path: str, black_card_path: str) -> None:
        self._open_home_loaded(member_home_path)
        self.home.click_black_card_banner()
        assert self.home.is_url_match(f"{black_card_path}(\\?|$)"), \
            f"點黑卡 banner 沒有導到 {black_card_path}，目前網址 {self.home.get_current_url()}"

    @allure.step("UI 開啟已停用的路由 {retired_path}，應導到 {target_path}")
    def open_retired_route_and_verify(self, retired_path: str, target_path: str) -> None:
        self.home.open(retired_path)
        assert self.home.is_url_match(f"{target_path}(\\?|$)", timeout=20_000), \
            f"{retired_path} 沒有導到 {target_path}，目前網址 {self.home.get_current_url()}"

    def _open_home_loaded(self, member_home_path: str) -> None:
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

    @allure.step("UI 以手機寬度 {width}x{height} 點底部導覽「{label}」，應導到 {target}")
    def open_page_from_mobile_nav_and_verify(self, member_home_path: str, width: int, height: int, label: str,
                                             target: str) -> None:
        self.nav.set_viewport(width, height)
        self._open_home_loaded(member_home_path)
        assert self.nav.is_mobile_tab_visible(label), f"手機版底部導覽沒有「{label}」"
        self.nav.click_mobile_tab(label)
        assert self.home.is_url_match(target), \
            f"點「{label}」沒有導到 {target}，目前網址 {self.home.get_current_url()}"

    @allure.step("UI 已登入時開啟訪客頁 {guest_path}，應導到 {member_home_path}")
    def open_guest_page_when_logged_in_and_verify(self, guest_path: str, member_home_path: str) -> None:
        self.home.open(guest_path)
        assert self.home.is_url_match(f"{member_home_path}(\\?|$)", timeout=20_000), \
            f"已登入開啟 {guest_path} 應導到會員首頁，目前網址 {self.home.get_current_url()}"

    @allure.step("UI 在會員首頁往下捲動 {scroll_times} 次，應載入更多不重複的候選人")
    def scroll_home_candidates_and_verify(self, member_home_path: str, scroll_times: int, scroll_px: int,
                                          min_new_cards: int) -> int:
        """回傳捲動後的卡片數"""
        self._open_home_loaded(member_home_path)
        before = self.home.get_candidate_ids()
        assert before, "首頁沒有候選人卡片"
        for _ in range(scroll_times):
            self.home.scroll_down(scroll_px)
        target = len(before) + min_new_cards
        assert self.home.is_candidate_count_at_least(target), f"捲動後卡片應至少有 {target} 張（原本 {len(before)} 張）"
        after = self.home.get_candidate_ids()
        dupes = sorted({i for i in after if after.count(i) > 1})
        assert not dupes, f"捲動載入後有重複的候選人：{dupes[:5]}"
        assert set(before) <= set(after), "捲動後原本的卡片不應消失"
        return len(after)

import allure

from api.model.post_model import Wish
from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.operator.wish_operator import WishOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class WishService:
    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.nav = MemberNavOperator(driver)
        self.wish = WishOperator(driver)

    @allure.step("UI 從導覽列「許願瓶」進入 {wish_path}，第一則願望應與 API 一致")
    def open_wishes_from_nav_and_verify(self, member_home_path: str, wish_path: str, expected: list[Wish]) -> None:
        self._open_member_home(member_home_path)
        self.nav.click_wish_nav()
        assert self.wish.is_url_match(f"{wish_path}(\\?|$)"), \
            f"沒有進入 {wish_path}，目前網址 {self.wish.get_current_url()}"
        assert expected, "API 沒有任何願望，無法比對"
        assert self.wish.is_wish_article_visible(), "許願瓶沒有任何願望卡片"
        content = self.wish.get_first_wish_content()
        assert content == expected[0].content.strip(), "第一則願望內文與 API 不一致"

    def _open_member_home(self, member_home_path: str) -> None:
        """導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目，所以先等候選人卡片出現"""
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

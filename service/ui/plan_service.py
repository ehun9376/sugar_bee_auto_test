import allure

from page_object.operator.member_home_operator import MemberHomeOperator
from page_object.operator.member_nav_operator import MemberNavOperator
from page_object.operator.plan_operator import PlanOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class PlanService:
    """會員方案只瀏覽，不訂閱、不購買"""

    def __init__(self, driver: PlaywrightDriver):
        self.home = MemberHomeOperator(driver)
        self.nav = MemberNavOperator(driver)
        self.plan = PlanOperator(driver)

    @allure.step("UI 從導覽列「會員方案」進入 {plan_path}")
    def open_plan_page_from_nav_and_verify(self, member_home_path: str, plan_path: str,
                                           durations: list[str]) -> None:
        self._open_member_home(member_home_path)
        self.nav.click_plan_nav()
        assert self.plan.is_url_match(f"{plan_path}(\\?|$)"), \
            f"沒有進入 {plan_path}，目前網址 {self.plan.get_current_url()}"
        for duration in durations:
            assert self.plan.is_plan_option_visible(duration), f"沒有「{duration}」方案"
        assert self.plan.is_vip_benefits_visible(), "沒有「訂閱 VIP 解鎖」權益說明"

    @allure.step("UI 選取方案「{duration}」，訂閱按鈕應顯示 {price} / {period}（不點擊訂閱）")
    def select_plan_option_and_verify(self, plan_path: str, duration: str, price: str, period: str) -> None:
        self.plan.open(plan_path)
        assert self.plan.is_plan_option_visible(duration), f"沒有「{duration}」方案"
        shown_price = self.plan.get_plan_price(duration)
        assert shown_price == price, f"「{duration}」價格應為 {price}，畫面為 {shown_price}"
        self.plan.click_plan_option(duration)
        assert self.plan.is_url_match(f"{plan_path}(\\?|$)"), "選取方案後不應離開方案頁"
        assert self.plan.is_subscribe_button_showing(price, period), \
            f"選取「{duration}」後訂閱按鈕沒有顯示 {price} / {period}"

    @allure.step("UI 從方案頁點黑卡「了解詳情」，應導到 {black_card_path}")
    def open_black_card_detail_and_verify(self, plan_path: str, black_card_path: str, price_text: str) -> None:
        self.plan.open(plan_path)
        self.plan.click_black_card_detail()
        assert self.plan.is_url_match(f"{black_card_path}(\\?|$)"), \
            f"沒有導到 {black_card_path}，目前網址 {self.plan.get_current_url()}"
        assert self.plan.is_black_card_heading_visible(), "黑卡頁沒有標題"
        assert self.plan.is_black_card_price_visible(price_text), f"黑卡頁沒有顯示價格「{price_text}」"

    def _open_member_home(self, member_home_path: str) -> None:
        """導覽列在載入後約 0.5 秒會往上位移一格，太早點會點到下一個項目，所以先等候選人卡片出現"""
        self.home.open(member_home_path)
        assert self.home.is_candidate_card_visible(), "會員首頁沒有載入完成"

    @allure.step("UI 開啟天使卡介紹頁，應顯示價格「{price_text}」（不購買）")
    def open_angel_card_detail_and_verify(self, angel_card_path: str, price_text: str) -> None:
        self.plan.open(angel_card_path)
        assert self.plan.is_angel_card_heading_visible(), "天使卡頁沒有標題"
        assert self.plan.is_card_price_visible(price_text), f"天使卡頁沒有顯示價格「{price_text}」"

    @allure.step("UI 非黑卡會員開啟黑卡專屬頁 {path}，應被導到 {redirect_path}")
    def open_black_card_only_page_and_verify(self, path: str, redirect_path: str) -> None:
        self.plan.open(path)
        assert self.plan.is_url_match(f"{redirect_path}(\\?|$)", timeout=20_000), \
            f"非黑卡會員開啟 {path} 應被導到 {redirect_path}，目前網址 {self.plan.get_current_url()}"

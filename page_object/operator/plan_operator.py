from page_object.core_page.base_operator import BaseOperator
from page_object.locator.plan_locator import PlanLocator


class PlanOperator(BaseOperator):
    """會員方案只瀏覽：沒有任何訂閱 / 購買按鈕的點擊方法"""

    def click_plan_option(self, duration: str) -> None:
        self.driver.click(PlanLocator.plan_option(duration))

    def click_black_card_detail(self) -> None:
        self.driver.click(PlanLocator.BLACK_CARD_DETAIL_BUTTON)

    def get_plan_price(self, duration: str) -> str:
        return self.driver.get_text(PlanLocator.plan_price(duration))

    def is_plan_option_visible(self, duration: str) -> bool:
        return self.driver.is_visible(PlanLocator.plan_option(duration), timeout=20_000)

    def is_vip_benefits_visible(self) -> bool:
        return self.driver.is_visible(PlanLocator.VIP_BENEFITS_HEADING)

    def is_subscribe_button_showing(self, price: str, period: str) -> bool:
        return self.driver.is_visible(PlanLocator.subscribe_button_for(price, period))

    def is_black_card_heading_visible(self) -> bool:
        return self.driver.is_visible(PlanLocator.BLACK_CARD_HEADING, timeout=20_000)

    def is_black_card_price_visible(self, price_text: str) -> bool:
        return self.driver.is_visible(PlanLocator.black_card_price(price_text))

    def is_angel_card_heading_visible(self) -> bool:
        return self.driver.is_visible(PlanLocator.ANGEL_CARD_HEADING, timeout=20_000)

    def is_card_price_visible(self, price_text: str) -> bool:
        return self.driver.is_visible(PlanLocator.card_price(price_text))

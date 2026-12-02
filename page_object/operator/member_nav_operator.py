from page_object.core_page.base_operator import BaseOperator
from page_object.locator.member_nav_locator import MemberNavLocator


class MemberNavOperator(BaseOperator):
    def click_match_nav(self) -> None:
        self.driver.click(MemberNavLocator.MATCH_NAV)

    def click_profile_nav(self) -> None:
        self.driver.click(MemberNavLocator.PROFILE_NAV)

    def click_wish_nav(self) -> None:
        self.driver.click(MemberNavLocator.WISH_NAV)

    def click_chat_nav(self) -> None:
        self.driver.click(MemberNavLocator.CHAT_NAV)

    def click_plan_nav(self) -> None:
        self.driver.click(MemberNavLocator.PLAN_NAV)

    def set_viewport(self, width: int, height: int) -> None:
        self.driver.set_viewport(width, height)

    def click_mobile_tab(self, label: str) -> None:
        self.driver.click(MemberNavLocator.mobile_tab(label))

    def is_mobile_tab_visible(self, label: str) -> bool:
        return self.driver.is_visible(MemberNavLocator.mobile_tab(label), timeout=20_000)

    def click_nav_item(self, label: str) -> None:
        self.driver.click(MemberNavLocator.nav_item(label))

    def is_nav_item_visible(self, label: str) -> bool:
        return self.driver.is_visible(MemberNavLocator.nav_item(label), timeout=20_000)

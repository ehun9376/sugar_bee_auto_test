from page_object.core_page.base_operator import BaseOperator
from page_object.locator.member_home_locator import MemberHomeLocator


class MemberHomeOperator(BaseOperator):
    def is_recommend_tab_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.RECOMMEND_TAB)

    def is_visitors_tab_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.VISITORS_TAB)

    def is_nearby_tab_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.NEARBY_TAB)

    def is_candidate_card_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.CANDIDATE_CARD, timeout=20_000)

    def click_visitors_tab(self) -> None:
        self.driver.click(MemberHomeLocator.VISITORS_TAB)

    def click_nearby_tab(self) -> None:
        self.driver.click(MemberHomeLocator.NEARBY_TAB)

    def is_visitor_count_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.VISITOR_COUNT, timeout=20_000)

    def get_visitor_count_text(self) -> str:
        return self.driver.get_text(MemberHomeLocator.VISITOR_COUNT)

    def get_reply_count_text(self) -> str:
        return self.driver.get_text(MemberHomeLocator.REPLY_COUNT)

    def is_visitors_empty_message_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.VISITORS_EMPTY_MESSAGE)

    def is_visitors_empty_message_hidden(self) -> bool:
        return self.driver.is_hidden(MemberHomeLocator.VISITORS_EMPTY_MESSAGE)

    def is_nearby_permission_title_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.NEARBY_PERMISSION_TITLE, timeout=20_000)

    def is_nearby_distance_visible(self, index: int) -> bool:
        return self.driver.is_visible(MemberHomeLocator.nearby_distance_at(index), timeout=20_000)

    def get_nearby_distance_text(self, index: int) -> str:
        return self.driver.get_text(MemberHomeLocator.nearby_distance_at(index))

    def is_nearby_vip_lock_visible(self) -> bool:
        return self.driver.is_visible(MemberHomeLocator.NEARBY_VIP_LOCK)

    def click_black_card_banner(self) -> None:
        self.driver.click(MemberHomeLocator.BLACK_CARD_BANNER)

    def get_candidate_ids(self) -> list[str]:
        return self.driver.get_all_attributes(MemberHomeLocator.CANDIDATE_CARD, "data-video-id")

    def scroll_down(self, dy: int) -> None:
        self.driver.scroll_by(dy)

    def is_candidate_count_at_least(self, count: int) -> bool:
        return self.driver.is_visible(MemberHomeLocator.candidate_card_at(count), timeout=20_000)

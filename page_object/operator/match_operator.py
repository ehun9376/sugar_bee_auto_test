from page_object.core_page.base_operator import BaseOperator
from page_object.locator.match_locator import MatchLocator


class MatchOperator(BaseOperator):
    def click_tab(self, tab_name: str) -> None:
        self.driver.click(MatchLocator.tab(tab_name))

    def click_skip(self) -> None:
        self.driver.click(MatchLocator.SKIP_BUTTON)

    def click_like(self) -> None:
        self.driver.click(MatchLocator.LIKE_BUTTON)

    def click_quota_exhausted_continue(self) -> None:
        self.driver.click(MatchLocator.QUOTA_EXHAUSTED_CONTINUE_BUTTON)

    def get_top_candidate_name(self) -> str:
        return self.driver.get_text(MatchLocator.TOP_CANDIDATE_NAME)

    def is_tab_visible(self, tab_name: str) -> bool:
        return self.driver.is_visible(MatchLocator.tab(tab_name))

    def is_top_candidate_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.TOP_CANDIDATE_NAME, timeout=20_000)

    def is_skip_button_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.SKIP_BUTTON)

    def is_like_button_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.LIKE_BUTTON)

    def is_top_candidate_changed(self, previous_name: str) -> bool:
        return self.driver.is_visible(MatchLocator.top_candidate_name_not(previous_name))

    def is_quota_exhausted_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.QUOTA_EXHAUSTED_TITLE)

    def is_quota_exhausted_hidden(self) -> bool:
        return self.driver.is_hidden(MatchLocator.QUOTA_EXHAUSTED_TITLE)

    def is_liked_user_visible(self, name: str) -> bool:
        return self.driver.is_visible(MatchLocator.liked_user(name), timeout=20_000)

    def is_liked_user_age_visible(self, name: str, age: int) -> bool:
        return self.driver.is_visible(MatchLocator.liked_user_age(name, age))

    def is_matches_empty_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.MATCHES_EMPTY_MESSAGE, timeout=20_000)

    def is_matches_empty_hidden(self) -> bool:
        return self.driver.is_hidden(MatchLocator.MATCHES_EMPTY_MESSAGE)

    def is_liked_me_empty_visible(self) -> bool:
        return self.driver.is_visible(MatchLocator.LIKED_ME_EMPTY_MESSAGE, timeout=20_000)

    def is_liked_me_empty_hidden(self) -> bool:
        return self.driver.is_hidden(MatchLocator.LIKED_ME_EMPTY_MESSAGE)

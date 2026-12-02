from page_object.core_page.base_operator import BaseOperator
from page_object.locator.profile_locator import ProfileLocator


class ProfileOperator(BaseOperator):
    def get_name(self) -> str:
        return self.driver.get_text(ProfileLocator.NAME_HEADING)

    def get_introduction(self) -> str:
        return self.driver.get_text(ProfileLocator.INTRODUCTION_TEXT)

    def is_name_visible(self) -> bool:
        return self.driver.is_visible(ProfileLocator.NAME_HEADING, timeout=20_000)

    def is_introduction_shown(self, text: str) -> bool:
        return self.driver.is_visible(ProfileLocator.introduction_is(text), timeout=20_000)

    def is_appearance_item_visible(self, text: str) -> bool:
        return self.driver.is_visible(ProfileLocator.appearance_item(text), timeout=20_000)

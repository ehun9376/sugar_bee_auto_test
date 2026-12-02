from page_object.core_page.base_operator import BaseOperator
from page_object.locator.common_locator import StorageKey
from page_object.locator.member_header_locator import MemberHeaderLocator


class MemberHeaderOperator(BaseOperator):
    def click_avatar(self) -> None:
        self.driver.click(MemberHeaderLocator.AVATAR_BUTTON)

    def click_bell(self) -> None:
        self.driver.click(MemberHeaderLocator.BELL)

    def click_menu_item(self, label: str) -> None:
        self.driver.click(MemberHeaderLocator.menu_item(label))

    def is_menu_name_visible(self, name: str) -> bool:
        return self.driver.is_visible(MemberHeaderLocator.menu_name(name))

    def is_menu_plan_status_visible(self, status: str) -> bool:
        return self.driver.is_visible(MemberHeaderLocator.menu_plan_status(status))

    def is_menu_item_visible(self, label: str) -> bool:
        return self.driver.is_visible(MemberHeaderLocator.menu_item(label))

    def get_user_token(self) -> str | None:
        return self.driver.get_local_storage(StorageKey.USER_TOKEN)

    def click_honey_floating_button(self) -> None:
        self.driver.click(MemberHeaderLocator.HONEY_FLOATING_BUTTON)

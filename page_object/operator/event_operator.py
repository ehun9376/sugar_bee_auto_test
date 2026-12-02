from page_object.core_page.base_operator import BaseOperator
from page_object.locator.event_locator import EventLocator as L


class EventOperator(BaseOperator):
    def click_view_plan(self) -> None:
        self.driver.click(L.VIEW_PLAN_BUTTON)

    def is_heading_visible(self, text: str) -> bool:
        return self.driver.is_visible(L.heading(text), timeout=20_000)

    def is_message_visible(self, text: str) -> bool:
        return self.driver.is_visible(L.message(text))

from page_object.core_page.base_operator import BaseOperator
from page_object.locator.guide_locator import GuideLocator


class GuideOperator(BaseOperator):
    def click_view_all(self) -> None:
        self.driver.click(GuideLocator.VIEW_ALL_LINK)

    def is_heading_visible(self, text: str) -> bool:
        return self.driver.is_visible(GuideLocator.heading(text), timeout=20_000)

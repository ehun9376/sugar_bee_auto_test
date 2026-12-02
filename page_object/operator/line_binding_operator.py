from page_object.core_page.base_operator import BaseOperator
from page_object.locator.line_binding_locator import LineBindingLocator as L


class LineBindingOperator(BaseOperator):
    def is_bind_link_visible(self) -> bool:
        return self.driver.is_visible(L.BIND_LINK, timeout=20_000)

    def get_bind_link_href(self) -> str | None:
        return self.driver.get_attribute(L.BIND_LINK, "href")

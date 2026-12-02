from page_object.core_page.base_operator import BaseOperator
from page_object.locator.public_page_locator import PublicPageLocator as L


class PublicPageOperator(BaseOperator):
    # ---- SEO ----
    def get_meta_robots(self) -> str | None:
        return self.driver.get_attribute(L.META_ROBOTS, "content")

    def get_canonical(self) -> str | None:
        return self.driver.get_attribute(L.CANONICAL, "href")

    def get_meta_description(self) -> str | None:
        return self.driver.get_attribute(L.META_DESCRIPTION, "content")

    def count_meta_description(self) -> int:
        return self.driver.count(L.META_DESCRIPTION)

    def count_h1(self, text: str) -> int:
        return self.driver.count(L.h1_is(text))

    def is_h1_visible(self, text: str) -> bool:
        return self.driver.is_visible(L.h1_is(text), timeout=20_000)

    # ---- 頁尾 / 語言 / 手機選單 ----
    def click_footer_item(self, label: str) -> None:
        self.driver.click(L.footer_item(label))

    def click_language_button(self, current: str) -> None:
        self.driver.click(L.language_button(current))

    def is_language_button_showing(self, label: str) -> bool:
        return self.driver.is_visible(L.language_button(label), timeout=20_000)

    def click_language_option(self, label: str) -> None:
        self.driver.click(L.language_option(label))

    def set_mobile_viewport(self, width: int, height: int) -> None:
        self.driver.set_viewport(width, height)

    def click_mobile_menu(self) -> None:
        self.driver.click(L.MOBILE_MENU_BUTTON)

    def click_mobile_menu_link(self, label: str, href: str) -> None:
        self.driver.click(L.mobile_menu_link(label, href))

    # ---- 部落格 ----
    def click_blog_section(self, href: str) -> None:
        self.driver.click(L.blog_section_link(href))

    def count_article_cards(self) -> int:
        return self.driver.count(L.ARTICLE_CARD)

    def is_blog_empty_message_visible(self) -> bool:
        return self.driver.is_visible(L.BLOG_EMPTY_MESSAGE)

    def is_blog_empty_message_hidden(self) -> bool:
        return self.driver.is_hidden(L.BLOG_EMPTY_MESSAGE)

    def get_first_article_title(self) -> str:
        return self.driver.get_text(L.FIRST_ARTICLE_TITLE)

    def click_first_article(self) -> None:
        self.driver.click(L.FIRST_ARTICLE_LINK)

    def get_first_article_href(self) -> str | None:
        return self.driver.get_attribute(L.FIRST_ARTICLE_LINK, "href")

    def get_article_card_hrefs(self) -> list[str]:
        return self.driver.get_all_attributes(L.ARTICLE_CARD, "href")

    def get_article_card_date(self, href: str) -> str:
        return self.driver.get_text(L.article_card_date(href))

    def wait_for_page_idle(self) -> None:
        self.driver.wait_for_idle()

"""公開頁（行銷頁、部落格、頁尾、語言、手機選單）。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator

_NAV = '//nav[@aria-label="主導航列"]'


class PublicPageLocator:
    # ---- SEO（head 內元素，不可見，只讀屬性 / 數量） ----
    META_DESCRIPTION = CoreLocator("meta description", '//meta[@name="description"]')
    META_ROBOTS = CoreLocator("meta robots", '//meta[@name="robots"]')
    CANONICAL = CoreLocator("canonical", '//link[@rel="canonical"]')

    @staticmethod
    def h1_is(text: str) -> CoreLocator:
        """不要求可見：首頁桌機版的 h1 是手機版區塊，畫面上隱藏"""
        return CoreLocator(f"h1「{text}」", f'//h1[normalize-space()="{text}"]')

    # ---- 頁尾（項目是 <div href="/policy">，靠 JS 導頁） ----
    @staticmethod
    def footer_item(label: str) -> CoreLocator:
        return CoreLocator(f"頁尾「{label}」", f'//footer//div[@href and normalize-space()="{label}"]')

    # ---- 語言切換（桌機主導航列；側邊選單裡也有一顆在畫面外） ----
    @staticmethod
    def language_button(current: str) -> CoreLocator:
        return CoreLocator(f"語言選單「{current}」", f'{_NAV}//button[normalize-space()="{current}"]')

    @staticmethod
    def language_option(label: str) -> CoreLocator:
        """選項按鈕由國旗與語言名稱兩個 span 組成"""
        return CoreLocator(f"語言選項「{label}」", f'{_NAV}//button[count(span)=2 and span[2][normalize-space()="{label}"]]')

    # ---- 手機版選單 ----
    MOBILE_MENU_BUTTON = CoreLocator("開啟選單", '//button[@aria-label="開啟選單"]', visible_only=True)

    @staticmethod
    def mobile_menu_link(label: str, href: str) -> CoreLocator:
        return CoreLocator(f"手機選單「{label}」", f'//a[@href="{href}" and normalize-space()="{label}"]', visible_only=True)

    # ---- 部落格 ----
    ARTICLE_CARD = CoreLocator("文章卡片", '//main//a[starts-with(@href,"/blog/") and .//h3]')
    # 分類頁：「此分類目前沒有文章」；城市頁：「XX 城市指南即將推出，敬請期待」
    BLOG_EMPTY_MESSAGE = CoreLocator(
        "沒有文章提示", '//main//p[contains(normalize-space(),"目前沒有文章") or contains(normalize-space(),"即將推出")]')

    @staticmethod
    def article_card_date(href: str) -> CoreLocator:
        """文章卡片（連到 href）上的發佈日期，例如「2026年10月23日」"""
        return CoreLocator(f"文章 {href} 的日期",
                           f'(//main//a[@href="{href}" and .//h3]//span[contains(normalize-space(),"年") '
                           f'and contains(normalize-space(),"月") and contains(normalize-space(),"日")])[1]')

    @staticmethod
    def blog_section_link(href: str) -> CoreLocator:
        """部落格首頁上的分類 / 城市入口（分類導覽列、城市卡片）"""
        return CoreLocator(f"部落格入口 {href}", f'//main//a[@href="{href}"]', visible_only=True)

    # 文章卡片是 <a href="/blog/..."> 內含 <h3> 標題
    FIRST_ARTICLE_LINK = CoreLocator("第一篇文章", '(//main//a[starts-with(@href,"/blog/") and .//h3])[1]')
    FIRST_ARTICLE_TITLE = CoreLocator("第一篇文章標題", '(//main//a[starts-with(@href,"/blog/") and .//h3])[1]//h3')

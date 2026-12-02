import allure

from page_object.operator.public_page_operator import PublicPageOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class PublicPageService:
    """不需登入的公開頁"""

    def __init__(self, driver: PlaywrightDriver):
        self.public = PublicPageOperator(driver)

    @allure.step("UI 開啟公開頁 {path}，檢查 SEO 設定")
    def open_page_and_verify_seo(self, path: str, title: str, h1: str, canonical: str, robots: str) -> None:
        status = self.public.open(path)
        assert status == 200, f"{path} 狀態碼應為 200，實際 {status}"
        assert self.public.get_page_title() == title, f"title 應為「{title}」，實際「{self.public.get_page_title()}」"
        if h1:
            assert self.public.count_h1(h1) >= 1, f"沒有 h1「{h1}」"
        assert self.public.get_canonical() == canonical, f"canonical 應為 {canonical}，實際 {self.public.get_canonical()}"
        assert self.public.get_meta_robots() == robots, f"robots 應為 {robots}，實際 {self.public.get_meta_robots()}"
        assert self.public.count_meta_description() == 1, \
            f"meta description 應只有 1 個，實際 {self.public.count_meta_description()} 個"
        assert self.public.get_meta_description(), "meta description 不應為空"

    @allure.step("UI 開啟不存在的網址 {path}，狀態碼應為 404")
    def open_not_found_page_and_verify(self, path: str) -> int:
        status = self.public.open(path)
        assert status == 404, f"不存在的網址狀態碼應為 404，實際 {status}"
        return status

    @allure.step("UI 點頁尾「{label}」，應導到 {target_path}")
    def open_page_from_footer_and_verify(self, landing_path: str, label: str, target_path: str) -> None:
        self.public.open(landing_path)
        self.public.click_footer_item(label)
        assert self.public.is_url_match(f"{target_path}([?#]|$)"), \
            f"點頁尾「{label}」沒有導到 {target_path}，目前網址 {self.public.get_current_url()}"

    @allure.step("UI 把語言從「{current}」切換為「{option}」，首頁 h1 應變成對應語言")
    def switch_language_and_verify(self, landing_path: str, current: str, option: str, expected_h1: str) -> None:
        self.public.open(landing_path)
        self.public.click_language_button(current)
        self.public.click_language_option(option)
        assert self.public.is_language_button_showing(option), f"切換後語言選單應顯示「{option}」"
        # 首頁桌機版的 h1 在手機版區塊（隱藏），只確認存在
        assert self.public.count_h1(expected_h1) >= 1, f"切換成「{option}」後首頁 h1 應為「{expected_h1}」"

    @allure.step("UI 以手機寬度 {width}x{height} 開啟選單並點「{label}」，應導到 {href}")
    def open_page_from_mobile_menu_and_verify(self, landing_path: str, width: int, height: int, label: str,
                                              href: str) -> None:
        self.public.set_mobile_viewport(width, height)
        self.public.open(landing_path)
        self.public.click_mobile_menu()
        self.public.click_mobile_menu_link(label, href)
        assert self.public.is_url_match(f"{href}([?#]|$)"), \
            f"手機選單點「{label}」沒有導到 {href}，目前網址 {self.public.get_current_url()}"

    @allure.step("UI 在部落格列表 {list_path} 點第一篇文章，文章頁 h1 應與卡片標題一致")
    def open_first_blog_article_and_verify(self, list_path: str) -> str:
        """回傳文章標題"""
        self.public.open(list_path)
        title = self.public.get_first_article_title()
        href = self.public.get_first_article_href()
        assert title and href, "部落格列表沒有文章"
        self.public.click_first_article()
        assert self.public.is_url_match(f"{href}([?#]|$)"), f"沒有進入文章 {href}，目前網址 {self.public.get_current_url()}"
        assert self.public.is_h1_visible(title), f"文章頁 h1 應為「{title}」"
        return title

    @allure.step("UI 從部落格首頁進入 {href}，title / h1 應正確，文章與空狀態提示一致")
    def open_blog_section_and_verify(self, blog_path: str, href: str, title: str, h1: str) -> int:
        """回傳該分類 / 城市的文章數"""
        self.public.open(blog_path)
        self.public.click_blog_section(href)
        assert self.public.is_url_match(f"{href}([?#]|$)"), f"沒有進入 {href}，目前網址 {self.public.get_current_url()}"
        assert self.public.is_h1_visible(h1), f"h1 應為「{h1}」"
        assert self.public.get_page_title() == title, f"title 應為「{title}」，實際「{self.public.get_page_title()}」"
        count = self.public.count_article_cards()
        if count == 0:
            assert self.public.is_blog_empty_message_visible(), "沒有文章時應顯示「目前沒有文章 / 即將推出」提示"
        else:
            assert self.public.is_blog_empty_message_hidden(), f"有 {count} 篇文章時不應顯示「目前沒有文章」"
        return count

    @allure.step("UI 開啟 {path}，文章卡片日期應等於發佈時間換算成台灣時間的日期")
    def open_page_article_dates_and_verify(self, path: str, expected_dates: dict[str, str]) -> int:
        """回傳比對的卡片數；expected_dates 為 {文章路徑: 「YYYY年M月D日」}"""
        self.public.open(path)
        self.public.wait_for_page_idle()  # 等瀏覽器接手（hydration）後再讀，比對使用者實際看到的日期
        hrefs = [h for h in dict.fromkeys(self.public.get_article_card_hrefs()) if h in expected_dates]
        assert hrefs, f"{path} 沒有可比對的文章卡片"
        mismatches = []
        for href in hrefs:
            shown = self.public.get_article_card_date(href)
            if shown != expected_dates[href]:
                mismatches.append(f"{href}：畫面 {shown}，應為 {expected_dates[href]}")
        assert not mismatches, f"{path} 有 {len(mismatches)} 張卡片日期不對：" + "；".join(mismatches[:5])
        return len(hrefs)

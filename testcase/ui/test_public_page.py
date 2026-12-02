import allure


@allure.feature("Sugarbee UI Test")
@allure.story("公開頁 SEO")
@allure.title("公開頁的 title、h1、canonical、robots")
@allure.description("開啟公開頁，確認狀態碼 200、title、h1、canonical、robots 正確，且 meta description 只有一個")
@allure.severity(allure.severity_level.NORMAL)
def test_open_public_page_seo(public_page_service, path, title, h1, canonical, robots):
    public_page_service.open_page_and_verify_seo(path, title, h1, canonical, robots)


@allure.feature("Sugarbee UI Test")
@allure.story("公開頁 SEO")
@allure.title("不存在的網址回 404")
@allure.description("開啟不存在的網址，確認 HTTP 狀態碼為 404")
@allure.severity(allure.severity_level.NORMAL)
def test_open_not_found_page(public_page_service, path):
    public_page_service.open_not_found_page_and_verify(path)


@allure.feature("Sugarbee UI Test")
@allure.story("公開頁導覽")
@allure.title("從頁尾進入各頁")
@allure.description("在首頁點頁尾項目，確認導到對應網址")
@allure.severity(allure.severity_level.MINOR)
def test_open_page_from_footer(public_page_service, landing_path, label, target_path):
    public_page_service.open_page_from_footer_and_verify(landing_path, label, target_path)


@allure.feature("Sugarbee UI Test")
@allure.story("公開頁導覽")
@allure.title("切換網站語言")
@allure.description("在首頁主導航列切換語言，確認首頁 h1 換成對應語言")
@allure.severity(allure.severity_level.NORMAL)
def test_switch_language(public_page_service, landing_path, current, option, expected_h1):
    public_page_service.switch_language_and_verify(landing_path, current, option, expected_h1)


@allure.feature("Sugarbee UI Test")
@allure.story("公開頁導覽")
@allure.title("手機版選單導覽")
@allure.description("用手機寬度開啟首頁，打開選單點連結，確認導到對應網址")
@allure.severity(allure.severity_level.NORMAL)
def test_open_page_from_mobile_menu(public_page_service, landing_path, width, height, label, href):
    public_page_service.open_page_from_mobile_menu_and_verify(landing_path, width, height, label, href)


@allure.feature("Sugarbee UI Test")
@allure.story("部落格")
@allure.title("從列表進入部落格文章")
@allure.description("在部落格最新文章列表點第一篇，確認進入文章頁且 h1 與卡片標題一致")
@allure.severity(allure.severity_level.NORMAL)
def test_open_first_blog_article(public_page_service, blog_list_path):
    public_page_service.open_first_blog_article_and_verify(blog_list_path)


@allure.feature("Sugarbee UI Test")
@allure.story("部落格")
@allure.title("部落格分類與城市指南頁")
@allure.description("從部落格首頁點進分類 / 城市頁，確認 title、h1 正確；有文章時不顯示空狀態，沒有文章時顯示「目前沒有文章」")
@allure.severity(allure.severity_level.MINOR)
def test_open_blog_section(public_page_service, blog_path, href, title, h1):
    public_page_service.open_blog_section_and_verify(blog_path, href, title, h1)


@allure.feature("Sugarbee UI Test")
@allure.story("前端錯誤")
@allure.title("公開頁沒有 JS 錯誤")
@allure.description("開啟公開頁並等網路閒置，確認沒有未捕捉的 JS 例外或 console.error（已知問題標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_public_page_without_errors(frontend_health_service, path):
    frontend_health_service.open_page_without_errors_and_verify(path)


@allure.feature("Sugarbee UI Test")
@allure.story("效能")
@allure.title("公開頁載入時間在門檻內")
@allure.description("開啟公開頁，確認 DOMContentLoaded 與 load 時間都在 yaml 設定的門檻內（門檻刻意放寬，用來抓明顯退步）")
@allure.severity(allure.severity_level.MINOR)
def test_open_public_page_within_budget(frontend_health_service, path, dcl_budget_ms, load_budget_ms):
    frontend_health_service.open_page_within_budget_and_verify(path, dcl_budget_ms, load_budget_ms)


@allure.feature("Sugarbee UI Test")
@allure.story("手機版排版")
@allure.title("公開頁手機寬度沒有橫向捲軸")
@allure.description("以手機寬度開啟公開頁，確認內容寬度不超過畫面寬度（已知問題標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_public_page_without_horizontal_scroll(frontend_health_service, path, width, height):
    frontend_health_service.open_page_without_horizontal_scroll_and_verify(path, width, height)


@allure.feature("Sugarbee UI Test")
@allure.story("多語系")
@allure.title("公開頁英文版沒有未翻譯的介面文字")
@allure.description("前置把語言 cookie 與 localStorage 都設為英文；開啟公開頁，確認沒有清單外的中文（已知未翻譯的列在 yaml，修好會提醒移除）")
@allure.severity(allure.severity_level.MINOR)
def test_open_public_page_in_english(english_public_language, public_i18n_service, path, known_untranslated, allowed):
    public_i18n_service.open_page_in_english_and_verify(path, known_untranslated, allowed)


@allure.feature("Sugarbee UI Test")
@allure.story("部落格")
@allure.title("文章卡片日期與發佈時間一致")
@allure.description("前置用 API 取得每篇文章 JSON-LD 的發佈時間並換算成台灣日期；開啟頁面等瀏覽器接手後，"
                    "確認每張文章卡片的日期都正確（已知時區換算錯誤的頁面標為 xfail）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_page_article_dates(article_publish_dates, public_page_service, path, article_pattern, timezone):
    public_page_service.open_page_article_dates_and_verify(path, article_publish_dates)


@allure.feature("Sugarbee UI Test")
@allure.story("前端品質")
@allure.title("公開頁圖片沒有破圖")
@allure.description("開啟公開頁並分段捲到底（觸發延遲載入），確認畫面上的圖片都載入成功")
@allure.severity(allure.severity_level.NORMAL)
def test_open_public_page_without_broken_images(frontend_health_service, path, scroll_steps, step_px):
    frontend_health_service.open_page_without_broken_images_and_verify(path, scroll_steps, step_px)


@allure.feature("Sugarbee UI Test")
@allure.story("無障礙")
@allure.title("公開頁圖示按鈕都有名稱")
@allure.description("檢查看得到的按鈕與連結都有可讀名稱（文字、aria-label、title、img alt），已知缺少的數量列在 yaml")
@allure.severity(allure.severity_level.MINOR)
def test_open_public_page_with_named_controls(frontend_health_service, path, known_unnamed):
    frontend_health_service.open_page_with_named_controls_and_verify(path, known_unnamed)


@allure.feature("Sugarbee UI Test")
@allure.story("效能")
@allure.title("公開頁 Core Web Vitals")
@allure.description("以桌機 / 手機寬度開啟公開頁，確認版面跳動（CLS）與最大內容出現時間（LCP）在 Google「良好」範圍")
@allure.severity(allure.severity_level.NORMAL)
def test_open_public_page_within_web_vitals(frontend_health_service, path, width, height, max_cls, max_lcp_ms):
    frontend_health_service.open_page_within_web_vitals_and_verify(path, width, height, max_cls, max_lcp_ms)

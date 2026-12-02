import allure


@allure.feature("Sugarbee API Test")
@allure.story("網站檔案")
@allure.title("robots.txt 擋住會員區並指向 sitemap")
@allure.description("取得 robots.txt，確認 User-agent: * 有 Disallow 會員區、登入頁、API，且有指向 sitemap.xml")
@allure.severity(allure.severity_level.NORMAL)
def test_get_robots(site_api_service, disallow, sitemap_url):
    site_api_service.get_robots_and_verify(disallow, sitemap_url)


@allure.feature("Sugarbee API Test")
@allure.story("網站檔案")
@allure.title("sitemap.xml 內容正確")
@allure.description("取得 sitemap.xml，確認網址數量足夠、包含主要公開頁、沒有會員區或登入註冊頁、沒有重複")
@allure.severity(allure.severity_level.NORMAL)
def test_get_sitemap(site_api_service, min_count, required_urls, forbidden_prefixes):
    site_api_service.get_sitemap_urls_and_verify(min_count, required_urls, forbidden_prefixes)


@allure.feature("Sugarbee API Test")
@allure.story("網站檔案")
@allure.title("sitemap.xml 的網址都能正常開啟")
@allure.description("逐一請求 sitemap.xml 的所有網址，確認都回 200（不跟隨轉址）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_all_sitemap_urls(site_api_service, min_count, required_urls, forbidden_prefixes):
    urls = site_api_service.get_sitemap_urls_and_verify(min_count, required_urls, forbidden_prefixes)
    site_api_service.open_all_sitemap_urls_and_verify(urls, len(urls))


@allure.feature("Sugarbee API Test")
@allure.story("網站檔案")
@allure.title("PWA manifest.json 設定正確")
@allure.description("取得 manifest.json，確認 start_url、display、必要尺寸的圖示存在且能開啟")
@allure.severity(allure.severity_level.MINOR)
def test_get_manifest(site_api_service, start_url, display, icon_sizes):
    site_api_service.get_manifest_and_verify(start_url, display, icon_sizes)


@allure.feature("Sugarbee API Test")
@allure.story("網站檔案")
@allure.title("頁面上的站內連結與圖片沒有斷掉")
@allure.description("爬 sitemap.xml 的所有頁面，收集站內連結與圖片並逐一請求，確認都回 200（已知斷連結列在 yaml，修好或出現新的都會失敗）")
@allure.severity(allure.severity_level.NORMAL)
def test_open_all_page_links(site_api_service, known_broken):
    pages = site_api_service.get_sitemap_urls_and_verify(1, [], [])
    site_api_service.open_all_page_links_and_verify(pages, len(pages), known_broken)


@allure.feature("Sugarbee API Test")
@allure.story("部落格 SEO")
@allure.title("部落格文章 SEO 設定正確")
@allure.description("從 sitemap 篩出所有部落格文章，逐篇檢查 title 唯一、h1 一個、canonical 與 og:url 指向自己、description 一個、og 標籤齊全且 og:image 能開、JSON-LD 為文章類型")
@allure.severity(allure.severity_level.NORMAL)
def test_open_all_blog_articles_seo(site_api_service, article_pattern, min_count, required_og, article_types):
    urls = site_api_service.get_blog_article_urls_and_verify(article_pattern, min_count)
    site_api_service.open_all_blog_articles_seo_and_verify(urls, len(urls), required_og, article_types)


@allure.feature("Sugarbee API Test")
@allure.story("轉址")
@allure.title("舊網址以永久轉址導到正式網址")
@allure.description("http → https、www → 不帶 www 都應為 301 / 308 永久轉址，保留路徑與查詢參數，最後回 200")
@allure.severity(allure.severity_level.NORMAL)
def test_follow_redirect(site_api_service, url, expected_final, statuses, max_hops):
    site_api_service.follow_redirect_and_verify(url, expected_final, statuses, max_hops)


@allure.feature("Sugarbee API Test")
@allure.story("快取")
@allure.title("網站 HTML 不被瀏覽器長期快取")
@allure.description("確認頁面 HTML 的 Cache-Control 為 max-age=0 / no-cache / no-store，部署後使用者能拿到新版")
@allure.severity(allure.severity_level.NORMAL)
def test_get_html_cache_header(site_api_service, base_url, path):
    site_api_service.get_html_cache_header_and_verify(base_url, path)


@allure.feature("Sugarbee API Test")
@allure.story("快取")
@allure.title("靜態檔長期快取")
@allure.description("抽查頁面引用的 /_next/static JS / CSS，確認 Cache-Control 有 immutable 且 max-age 至少一年")
@allure.severity(allure.severity_level.MINOR)
def test_get_static_asset_cache_headers(site_api_service, path, min_max_age, sample):
    site_api_service.get_static_asset_cache_headers_and_verify(path, min_max_age, sample)

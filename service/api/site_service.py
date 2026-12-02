import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

import allure

from api.model.site_model import Manifest, RobotsRules
from api.operation.site_operation import SiteOperation
from core.rest_client import RestClient


class SiteApiService:
    def __init__(self, client: RestClient, absolute_client: RestClient | None = None):
        self.site = SiteOperation(client, absolute_client)

    @allure.step("API 取得 robots.txt，應擋住 {disallow} 並指向 sitemap")
    def get_robots_and_verify(self, disallow: list[str], sitemap_url: str) -> RobotsRules:
        status, rules = self.site.get_robots()
        assert status == 200, f"robots.txt 狀態碼應為 200，實際 {status}"
        for path in disallow:
            assert path in rules.disallow, f"robots.txt 應 Disallow {path}，實際 {rules.disallow}"
        assert sitemap_url in rules.sitemaps, f"robots.txt 應指向 {sitemap_url}，實際 {rules.sitemaps}"
        return rules

    @allure.step("API 取得 sitemap.xml，應至少有 {min_count} 個網址且包含必要頁面")
    def get_sitemap_urls_and_verify(self, min_count: int, required_urls: list[str],
                                    forbidden_prefixes: list[str]) -> list[str]:
        status, urls = self.site.get_sitemap_urls()
        assert status == 200, f"sitemap.xml 狀態碼應為 200，實際 {status}"
        assert len(urls) >= min_count, f"sitemap 網址應至少 {min_count} 個，實際 {len(urls)}"
        for url in required_urls:
            assert url in urls, f"sitemap 應包含 {url}"
        leaked = [u for u in urls for prefix in forbidden_prefixes if u.startswith(prefix)]
        assert not leaked, f"sitemap 不應包含會員區 / 不公開的網址：{leaked[:5]}"
        assert len(urls) == len(set(urls)), "sitemap 有重複的網址"
        return urls

    @allure.step("API 逐一開啟 sitemap 的 {count} 個網址，都應回 200")
    def open_all_sitemap_urls_and_verify(self, urls: list[str], count: int, workers: int = 6) -> int:
        """回傳檢查的網址數"""
        with ThreadPoolExecutor(workers) as pool:
            results = list(pool.map(lambda u: (u, self.site.get_page_status(u)), urls))
        broken = [(u, s) for u, s in results if s != 200]
        assert not broken, f"sitemap 有 {len(broken)} 個網址不是 200：{broken[:5]}"
        return len(results)

    @allure.step("API 取得 manifest.json，start_url 應為 {start_url}、display 應為 {display}")
    def get_manifest_and_verify(self, start_url: str, display: str, icon_sizes: list[str]) -> Manifest:
        status, manifest = self.site.get_manifest()
        assert status == 200, f"manifest.json 狀態碼應為 200，實際 {status}"
        assert manifest.start_url == start_url, f"start_url 應為 {start_url}，實際 {manifest.start_url}"
        assert manifest.display == display, f"display 應為 {display}，實際 {manifest.display}"
        sizes = {icon.sizes for icon in manifest.icons}
        for size in icon_sizes:
            assert size in sizes, f"manifest 缺少 {size} 圖示"
        for icon in manifest.icons:
            icon_status = self.site.get_page_status(icon.src)
            assert icon_status == 200, f"圖示 {icon.src} 狀態碼應為 200，實際 {icon_status}"
        return manifest

    @allure.step("API 檢查 {page_count} 個頁面上的站內連結與圖片都能開啟（排除已知斷連結）")
    def open_all_page_links_and_verify(self, pages: list[str], page_count: int, known_broken: list[str],
                                       workers: int = 6) -> dict:
        """回傳 {斷掉的網址: [出現在哪些頁面]}（只含已知的斷連結）"""
        with ThreadPoolExecutor(workers) as pool:
            scanned = list(pool.map(lambda u: (u, self.site.get_page_resources(u)), pages))
        sources: dict[str, set[str]] = {}
        for page, (status, links, images) in scanned:
            assert status == 200, f"頁面 {page} 狀態碼應為 200，實際 {status}"
            for target in links | images:
                sources.setdefault(target, set()).add(page)
        with ThreadPoolExecutor(workers) as pool:
            statuses = dict(pool.map(lambda u: (u, self.site.get_url_status(u)), sorted(sources)))
        broken = {u: sorted(sources[u]) for u, s in statuses.items() if s != 200}
        known = {k.rstrip("/") for k in known_broken}
        new_broken = {u: p for u, p in broken.items() if u.rstrip("/") not in known}
        fixed = sorted(k for k in known if k not in {u.rstrip("/") for u in broken})
        assert not new_broken, "出現新的斷連結：" + "；".join(f"{u}（在 {p[:3]}）" for u, p in list(new_broken.items())[:5])
        assert not fixed, f"這些已知斷連結已經修好，請從 yaml 的 known_broken 移除：{fixed}"
        return broken

    @allure.step("API 檢查 {count} 篇部落格文章的 SEO（title、h1、canonical、description、og、JSON-LD）")
    def open_all_blog_articles_seo_and_verify(self, article_urls: list[str], count: int, required_og: list[str],
                                              article_types: list[str]) -> int:
        """回傳檢查的文章數"""
        assert article_urls, "sitemap 裡沒有任何部落格文章"
        with ThreadPoolExecutor(6) as pool:
            pages = list(pool.map(self.site.get_page_seo, article_urls))
        problems, titles = [], {}
        for p in pages:
            issues = []
            if p.status != 200:
                issues.append(f"狀態碼 {p.status}")
            if not p.title:
                issues.append("沒有 title")
            if p.h1_count != 1:
                issues.append(f"h1 有 {p.h1_count} 個")
            if p.canonicals != [p.url]:
                issues.append(f"canonical 應指向自己，實際 {p.canonicals}")
            if len(p.descriptions) != 1 or not p.descriptions[0]:
                issues.append(f"meta description 有 {len(p.descriptions)} 個")
            missing_og = [k for k in required_og if not p.og.get(k)]
            if missing_og:
                issues.append(f"缺少 {missing_og}")
            if p.og.get("og:url") and p.og["og:url"] != p.url:
                issues.append(f"og:url 應指向自己，實際 {p.og['og:url']}")
            if p.jsonld_errors:
                issues.append(f"{p.jsonld_errors} 段 JSON-LD 無法解析")
            if not set(article_types) & set(p.jsonld_types):
                issues.append(f"JSON-LD 沒有文章類型 {article_types}，實際 {p.jsonld_types}")
            if p.og.get("og:image") and self.site.get_url_status(p.og["og:image"]) != 200:
                issues.append(f"og:image 打不開 {p.og['og:image']}")
            titles.setdefault(p.title, []).append(p.url)
            if issues:
                problems.append(f"{p.url}：{'、'.join(issues)}")
        dup = {t: u for t, u in titles.items() if t and len(u) > 1}
        assert not dup, f"有重複的 title：{dup}"
        assert not problems, f"{len(problems)} 篇文章 SEO 有問題：" + "；".join(problems[:5])
        return len(pages)

    @allure.step("API 從 sitemap 篩出部落格文章網址（{pattern}）")
    def get_blog_article_urls_and_verify(self, pattern: str, min_count: int) -> list[str]:
        urls = self.get_sitemap_urls_and_verify(1, [], [])
        articles = [u for u in urls if re.fullmatch(pattern, u)]
        assert len(articles) >= min_count, f"部落格文章應至少 {min_count} 篇，實際 {len(articles)} 篇"
        return articles

    @allure.step("API 取得每篇部落格文章的發佈日期（換算成 {timezone} 的日期）")
    def get_blog_article_publish_dates_and_verify(self, pattern: str, timezone: str) -> dict[str, str]:
        """回傳 {文章路徑: 「YYYY年M月D日」}，日期依 JSON-LD 的 datePublished 換算成指定時區"""
        urls = self.get_blog_article_urls_and_verify(pattern, 1)
        with ThreadPoolExecutor(6) as pool:
            pages = list(pool.map(self.site.get_page_seo, urls))
        dates = {}
        for p in pages:
            assert p.date_published, f"{p.url} 的 JSON-LD 沒有 datePublished"
            local = datetime.fromisoformat(p.date_published.replace("Z", "+00:00")).astimezone(ZoneInfo(timezone))
            dates[urlparse(p.url).path] = f"{local.year}年{local.month}月{local.day}日"
        return dates

    @allure.step("API {url} 應以永久轉址（{statuses}）在 {max_hops} 次內轉到 {expected_final}")
    def follow_redirect_and_verify(self, url: str, expected_final: str, statuses: list[int], max_hops: int) -> int:
        """回傳轉址次數"""
        hops = self.site.get_redirect_chain(url, max_hops)
        redirects = hops[:-1]
        assert redirects, f"{url} 沒有轉址（狀態碼 {hops[-1].status}）"
        bad = [f"{h.url} → {h.status}" for h in redirects if h.status not in statuses]
        assert not bad, f"轉址應為永久轉址 {statuses}：{bad}"
        final = hops[-1]
        assert final.status == 200, f"轉址鏈最後應回 200，實際 {final.url} → {final.status}"
        assert final.url == expected_final, f"{url} 最終應到 {expected_final}，實際到 {final.url}"
        return len(redirects)

    @allure.step("API 網站頁面 {path} 的 HTML 不應被瀏覽器長期快取（max-age=0 或 no-cache / no-store）")
    def get_html_cache_header_and_verify(self, base_url: str, path: str) -> str:
        header = self.site.get_cache_header(base_url.rstrip("/") + path)
        assert header.status == 200, f"{path} 狀態碼應為 200，實際 {header.status}"
        d = header.directives
        ok = d.get("max-age") == "0" or "no-cache" in d or "no-store" in d
        assert ok, f"{path} 的 HTML 會被瀏覽器快取，部署後使用者可能看到舊版：Cache-Control = {header.cache_control!r}"
        return header.cache_control

    @allure.step("API {path} 引用的靜態檔應長期快取（immutable、max-age ≥ {min_max_age}）")
    def get_static_asset_cache_headers_and_verify(self, path: str, min_max_age: int, sample: int) -> int:
        """回傳檢查的檔案數"""
        urls = self.site.get_static_asset_urls(path, sample)
        assert urls, f"{path} 沒有引用任何 /_next/static 檔案"
        problems = []
        for url in urls:
            h = self.site.get_cache_header(url)
            max_age = int(h.directives.get("max-age") or 0)
            if h.status != 200 or "immutable" not in h.directives or max_age < min_max_age:
                problems.append(f"{url.rsplit('/', 1)[-1]}：{h.status} {h.cache_control!r}")
        assert not problems, f"靜態檔快取設定不足：{problems[:5]}"
        return len(urls)

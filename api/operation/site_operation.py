import html
import json
import re
from urllib.parse import urljoin, urlparse

from api.model.site_model import Manifest, PageSeo, RobotsRules
from api.path.site_path import AbsoluteUrlPath, SitePath
from core.rest_client import RestClient

_HEADERS = {"User-Agent": "Mozilla/5.0 (sugarbee-autotest)"}


class SiteOperation:
    """每個方法回傳 (status_code, 解析後的資料)"""

    def __init__(self, client: RestClient, absolute_client: RestClient | None = None):
        self.path = SitePath(client)
        self.absolute = AbsoluteUrlPath(absolute_client) if absolute_client else None

    def get_robots(self) -> tuple[int, RobotsRules | None]:
        res = self.path.get_read_robots(_HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        allow, disallow, sitemaps, in_star = [], [], [], False
        for raw in res.text.splitlines():
            line = raw.split("#", 1)[0].strip()
            if not line or ":" not in line:
                continue
            key, value = (part.strip() for part in line.split(":", 1))
            key = key.lower()
            if key == "user-agent":
                in_star = value == "*"
            elif key == "sitemap":
                sitemaps.append(value)
            elif in_star and key == "allow":
                allow.append(value)
            elif in_star and key == "disallow":
                disallow.append(value)
        return res.status_code, RobotsRules(allow=allow, disallow=disallow, sitemaps=sitemaps)

    def get_sitemap_urls(self) -> tuple[int, list[str] | None]:
        res = self.path.get_read_sitemap(_HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", res.text)

    def get_manifest(self) -> tuple[int, Manifest | None]:
        res = self.path.get_read_manifest(_HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, Manifest.model_validate(res.json())

    def get_page_status(self, url: str) -> int:
        """回傳頁面的狀態碼（不跟隨轉址）；url 可為完整網址或路徑"""
        parsed = urlparse(url)
        path = (parsed.path or "/") + (f"?{parsed.query}" if parsed.query else "")
        return self.path.get_read_page(path, _HEADERS).status_code

    def get_page_resources(self, url: str) -> tuple[int, set[str], set[str]]:
        """取得頁面 HTML 中的站內連結與圖片（完整網址）；回傳 (status_code, 連結, 圖片)"""
        parsed = urlparse(url)
        res = self.path.get_read_page(parsed.path or "/", _HEADERS)
        if res.status_code != 200:
            return res.status_code, set(), set()
        host = urlparse(self.path.client.base_url).netloc
        links = {urljoin(url, h).split("?")[0] for h in re.findall(r'<a[^>]+href="([^"#]+)"', res.text)}
        links = {l for l in links if urlparse(l).netloc == host}
        images = {urljoin(url, s) for s in re.findall(r'<img[^>]+src="([^"]+)"', res.text) if not s.startswith("data:")}
        return res.status_code, links, images

    def get_url_status(self, url: str) -> int:
        """請求完整網址（跟隨轉址），回傳最終狀態碼"""
        return self.absolute.get_read_url(url, _HEADERS).status_code

    def get_page_seo(self, url: str) -> PageSeo:
        parsed = urlparse(url)
        res = self.path.get_read_page(parsed.path or "/", _HEADERS)
        text = res.text if res.status_code == 200 else ""
        types, errors, published = [], 0, None
        for block in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', text, re.S):
            try:
                data = json.loads(block)
            except ValueError:
                errors += 1
                continue
            nodes = data if isinstance(data, list) else data.get("@graph", [data])
            types += [str(n.get("@type")) for n in nodes if isinstance(n, dict)]
            published = published or next((n["datePublished"] for n in nodes
                                           if isinstance(n, dict) and n.get("datePublished")), None)
        return PageSeo(
            url=url, status=res.status_code,
            title=html.unescape((re.findall(r"<title>(.*?)</title>", text) or [""])[0]),
            h1_count=len(re.findall(r"<h1[\s>]", text)),
            canonicals=re.findall(r'<link rel="canonical" href="([^"]+)"', text),
            descriptions=[html.unescape(d) for d in re.findall(r'<meta name="description" content="([^"]*)"', text)],
            og={k: html.unescape(v) for k, v in re.findall(r'<meta property="(og:[a-z_:]+)" content="([^"]*)"', text)},
            jsonld_types=types, jsonld_errors=errors, date_published=published)

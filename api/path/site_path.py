"""網站本身的公開檔案（robots.txt、sitemap.xml、manifest.json）與頁面，不需認證"""
import requests

from core.rest_client import RestClient


class SitePath:
    def __init__(self, client: RestClient):
        self.client = client

    def get_read_robots(self, headers: dict) -> requests.Response:
        return self.client.get("/robots.txt", headers=headers)

    def get_read_sitemap(self, headers: dict) -> requests.Response:
        return self.client.get("/sitemap.xml", headers=headers)

    def get_read_manifest(self, headers: dict) -> requests.Response:
        return self.client.get("/manifest.json", headers=headers)

    def get_read_page(self, path: str, headers: dict) -> requests.Response:
        return self.client.get(path, headers=headers, allow_redirects=False)


class AbsoluteUrlPath:
    """用完整網址請求（例如 CDN 上的圖片）；client 需以空字串為 base_url 建立"""

    def __init__(self, client: RestClient):
        self.client = client

    def get_read_url(self, url: str, headers: dict) -> requests.Response:
        return self.client.get(url, headers=headers, allow_redirects=True)

    def get_read_url_no_redirect(self, url: str, headers: dict) -> requests.Response:
        return self.client.get(url, headers=headers, allow_redirects=False)

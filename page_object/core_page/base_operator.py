"""底層：所有 Operator 的父類別，持有 driver"""
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class BaseOperator:
    def __init__(self, driver: PlaywrightDriver):
        self.driver = driver

    def open(self, path: str) -> int | None:
        """開啟頁面，回傳 HTTP 狀態碼"""
        return self.driver.goto(path)

    def go_back(self) -> None:
        self.driver.go_back()

    def reload(self) -> None:
        self.driver.reload()

    def get_navigation_timing(self) -> dict:
        return self.driver.get_navigation_timing()

    def get_page_title(self) -> str:
        return self.driver.get_title()

    def get_current_url(self) -> str:
        return self.driver.current_url()

    def is_url_match(self, pattern: str, timeout: int | None = None) -> bool:
        return self.driver.wait_for_url(pattern, timeout)

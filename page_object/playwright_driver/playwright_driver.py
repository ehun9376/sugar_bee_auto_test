"""底層：包裝 Playwright Page，Operator 只透過這裡操作瀏覽器"""
import json
import re
import time

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Locator, Page

from common.logger import get_logger
from page_object.core_page.core_locator import CoreLocator

logger = get_logger(__name__)


class PlaywrightDriver:
    def __init__(self, page: Page, timeout: int = 10_000):
        self.page = page
        self.timeout = timeout

    # ---- 元素 ----
    def find(self, loc: CoreLocator) -> Locator:
        element = self.page.locator(f"xpath={loc.xpath}")
        if loc.visible_only:
            element = element.filter(visible=True)
        return element.first

    def click(self, loc: CoreLocator) -> None:
        logger.info("點擊 %s", loc.name)
        self.find(loc).click(timeout=self.timeout)

    def fill(self, loc: CoreLocator, text: str, secret: bool = False) -> None:
        logger.info("輸入 %s：%s", loc.name, "***" if secret else text)
        self.find(loc).fill(text, timeout=self.timeout)

    def upload_via_file_chooser(self, loc: CoreLocator, file_path: str) -> None:
        """點擊會開啟檔案選擇視窗的元素，並選擇 file_path"""
        logger.info("上傳檔案 %s → %s", file_path, loc.name)
        with self.page.expect_file_chooser(timeout=self.timeout) as chooser:
            self.find(loc).click(timeout=self.timeout)
        chooser.value.set_files(file_path)

    def get_all_texts(self, loc: CoreLocator) -> list[str]:
        """所有符合（且可見，若 visible_only）元素的文字"""
        elements = self.page.locator(f"xpath={loc.xpath}")
        if loc.visible_only:
            elements = elements.filter(visible=True)
        return [t.strip() for t in elements.all_inner_texts()]

    def get_all_attributes(self, loc: CoreLocator, name: str) -> list[str]:
        """所有符合（且可見，若 visible_only）元素的某個屬性值（沒有該屬性的略過）"""
        elements = self.page.locator(f"xpath={loc.xpath}")
        if loc.visible_only:
            elements = elements.filter(visible=True)
        values = elements.evaluate_all(f"els => els.map(e => e.getAttribute({name!r}))")
        return [v.strip() for v in values if v]

    def type_text(self, loc: CoreLocator, text: str, delay_ms: int = 5) -> None:
        """一個字一個字輸入（模擬使用者打字，會觸發前端的長度限制）"""
        logger.info("逐字輸入 %s（%s 字）", loc.name, len(text))
        self.find(loc).press_sequentially(text, delay=delay_ms, timeout=self.timeout * 3)

    def get_input_value(self, loc: CoreLocator) -> str:
        return self.find(loc).input_value(timeout=self.timeout)

    def press_key(self, key: str) -> None:
        logger.info("按鍵 %s", key)
        self.page.keyboard.press(key)

    def is_focused(self, loc: CoreLocator) -> bool:
        return self.find(loc).evaluate("e => e === document.activeElement")

    def get_text(self, loc: CoreLocator) -> str:
        return self.find(loc).inner_text(timeout=self.timeout).strip()

    def get_attribute(self, loc: CoreLocator, name: str) -> str | None:
        """讀取元素屬性（不需可見，例如 <meta>、<link>）；元素不存在時回傳 None"""
        element = self.page.locator(f"xpath={loc.xpath}").first
        if element.count() == 0:
            return None
        return element.get_attribute(name, timeout=self.timeout)

    def count(self, loc: CoreLocator) -> int:
        """符合的元素數量（不等待、不需可見）"""
        return self.page.locator(f"xpath={loc.xpath}").count()

    def wait_visible(self, loc: CoreLocator, timeout: int | None = None) -> None:
        self.find(loc).wait_for(state="visible", timeout=timeout or self.timeout)

    def is_visible(self, loc: CoreLocator, timeout: int | None = None) -> bool:
        try:
            self.wait_visible(loc, timeout)
            return True
        except PlaywrightError:
            return False

    def is_hidden(self, loc: CoreLocator, timeout: int | None = None) -> bool:
        """等元素消失（不存在或不可見），消失回傳 True，逾時仍可見回傳 False"""
        try:
            self.page.locator(f"xpath={loc.xpath}").first.wait_for(state="hidden", timeout=timeout or self.timeout)
            return True
        except PlaywrightError:
            return False

    def is_enabled(self, loc: CoreLocator) -> bool:
        return self.is_visible(loc) and self.find(loc).is_enabled()

    # ---- 頁面 ----
    def goto(self, url: str) -> int | None:
        """前往網址，回傳 HTTP 狀態碼（同頁導航等沒有回應時為 None）"""
        logger.info("前往 %s", url)
        response = self.page.goto(url)
        return response.status if response else None

    def current_url(self) -> str:
        return self.page.url

    def go_back(self) -> None:
        logger.info("上一頁")
        try:
            self.page.go_back()
        except PlaywrightError:
            pass  # 返回過程中被前端導走時忽略，由呼叫端檢查網址

    def reload(self) -> None:
        logger.info("重新整理")
        self.page.reload()

    def get_navigation_timing(self) -> dict:
        """目前頁面的載入時間（毫秒）：dom_content_loaded、load"""
        return self.page.evaluate("""() => {
            const n = performance.getEntriesByType('navigation')[0];
            return n ? {dom_content_loaded: n.domContentLoadedEventEnd, load: n.loadEventEnd} : {};
        }""")

    def get_horizontal_overflow(self) -> dict:
        """頁面寬度：scroll_width > client_width 表示會出現橫向捲軸"""
        return self.page.evaluate("""() => ({
            scroll_width: document.documentElement.scrollWidth,
            client_width: document.documentElement.clientWidth })""")

    def get_broken_images(self) -> list[str]:
        """畫面上有尺寸、但載入失敗（naturalWidth 為 0）的圖片網址"""
        return self.page.evaluate("""() => [...document.querySelectorAll('img')]
            .filter(i => i.currentSrc && !i.currentSrc.startsWith('data:') && i.getBoundingClientRect().width > 0)
            .filter(i => i.complete && i.naturalWidth === 0).map(i => i.currentSrc)""")

    def get_unnamed_controls(self) -> list[str]:
        """看得到、但沒有可讀名稱（文字、aria-label、title、aria-labelledby、img alt）的按鈕與連結，回傳簡短描述"""
        return self.page.evaluate("""() => [...document.querySelectorAll('button, [role=button], a[href]')].filter(b => {
            const r = b.getBoundingClientRect();
            if (!r.width || !r.height || getComputedStyle(b).visibility === 'hidden') return false;
            const name = (b.innerText || '').trim() || b.getAttribute('aria-label') || b.getAttribute('title')
                || b.getAttribute('aria-labelledby') || [...b.querySelectorAll('img[alt]')].map(i => i.alt.trim()).join('');
            return !name;
        }).map(b => b.tagName.toLowerCase() + (b.getAttribute('href') ? '[href=' + b.getAttribute('href') + ']' : '')
            + ' .' + String(b.className && b.className.baseVal === undefined ? b.className : '').trim().split(/\\s+/).slice(0, 4).join('.'))""")

    def scroll_by(self, dy: int) -> None:
        logger.info("往下捲動 %s px", dy)
        self.page.mouse.wheel(0, dy)

    def set_cookie(self, name: str, value: str, url: str) -> None:
        logger.info("設定 cookie %s=%s", name, value)
        self.page.context.add_cookies([{"name": name, "value": value, "url": url}])

    def get_title(self) -> str:
        return self.page.title()

    def set_viewport(self, width: int, height: int) -> None:
        logger.info("視窗大小改為 %sx%s", width, height)
        self.page.set_viewport_size({"width": width, "height": height})

    def wait_for_url(self, pattern: str, timeout: int | None = None) -> bool:
        """等網址符合 regex（用 re.search），符合回傳 True，逾時回傳 False。
        用輪詢而不是 page.wait_for_url：後者在頁面導頁中途可能直接拋錯，
        遇到「載入後才被前端導走」（例如被登出）的情況會誤判為不符合。"""
        regex = re.compile(pattern)
        deadline = time.monotonic() + (timeout or self.timeout) / 1000
        while True:
            if regex.search(self.page.url):
                return True
            if time.monotonic() >= deadline:
                return False
            self.page.wait_for_timeout(250)

    # ---- 瀏覽器狀態 ----
    def get_local_storage(self, key: str) -> str | None:
        """頁面正在導頁時執行環境會被銷毀，等載入完成後重試"""
        for attempt in range(3):
            try:
                return self.page.evaluate("k => window.localStorage.getItem(k)", key)
            except PlaywrightError as e:
                if "context was destroyed" not in str(e) or attempt == 2:
                    raise
                self.page.wait_for_load_state()
        return None

    def set_local_storage(self, key: str, value: str) -> None:
        self.page.evaluate("([k, v]) => window.localStorage.setItem(k, v)", [key, value])

    def has_html_class(self, class_name: str) -> bool:
        return self.page.evaluate("c => document.documentElement.classList.contains(c)", class_name)

    def wait_html_class(self, class_name: str, present: bool, timeout: int | None = None) -> bool:
        try:
            self.page.wait_for_function(
                "([c, p]) => document.documentElement.classList.contains(c) === p",
                arg=[class_name, present],
                timeout=timeout or self.timeout,
            )
            return True
        except PlaywrightError:
            return False

    def add_init_script(self, script: str) -> None:
        """每次載入頁面時、在網站自己的程式執行前先執行 script（用來預先寫入 storage 或模擬瀏覽器狀態）"""
        self.page.add_init_script(script)

    def set_local_storage_before_load(self, values: dict) -> None:
        """在網站程式執行前寫入 localStorage；同一個分頁只寫一次，之後的 reload / 導頁保留網站寫入的值"""
        script = """
        (() => {
          if (sessionStorage.getItem('__autotest_ls_seeded')) return;
          const values = %s;
          for (const [k, v] of Object.entries(values)) localStorage.setItem(k, v);
          sessionStorage.setItem('__autotest_ls_seeded', '1');
        })();
        """ % json.dumps(values, ensure_ascii=False)
        self.add_init_script(script)

    # ---- Core Web Vitals ----
    def observe_web_vitals(self) -> None:
        """在頁面載入前開始記錄 CLS（版面跳動）與 LCP（最大內容出現時間）"""
        self.add_init_script("""(() => { window.__autotestVitals = {cls: 0, lcp: 0};
            new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__autotestVitals.cls += e.value; })
                .observe({type: 'layout-shift', buffered: true});
            new PerformanceObserver(l => { const es = l.getEntries(); window.__autotestVitals.lcp = es[es.length - 1].startTime; })
                .observe({type: 'largest-contentful-paint', buffered: true}); })();""")

    def get_web_vitals(self) -> dict:
        return self.page.evaluate("() => window.__autotestVitals || {}")

    # ---- 前端錯誤收集 ----
    def start_error_capture(self) -> list[str]:
        """開始收集頁面錯誤（未捕捉的 JS 例外、console.error），回傳會持續累積的 list"""
        errors: list[str] = []
        self.page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        self.page.on("console", lambda m: m.type == "error" and errors.append(f"console.error: {m.text}"))
        return errors

    def wait_for_idle(self, timeout: int = 10_000) -> None:
        """等網路閒置（有長連線時不一定會閒置，逾時就繼續）"""
        try:
            self.page.wait_for_load_state("networkidle", timeout=timeout)
        except PlaywrightError:
            pass

    # ---- 攔截網路（模擬後端錯誤，不會真的影響後端） ----
    def mock_response(self, url_glob: str, status: int, body: dict, times: int | None = None) -> list:
        """把符合 url_glob 的請求改成回傳指定的狀態碼與 JSON；times=None 表示每次都攔截。
        回傳一個 list，每攔截一次會 append 一筆，可用來算次數"""
        hits: list = []

        def handler(route):
            if times is None or len(hits) < times:
                hits.append(route.request.url)
                route.fulfill(status=status, content_type="application/json", body=json.dumps(body, ensure_ascii=False))
            else:
                route.continue_()

        logger.info("攔截 %s → %s", url_glob, status)
        self.page.route(url_glob, handler)
        return hits

    def abort_request(self, url_glob: str, times: int | None = None) -> list:
        """讓符合 url_glob 的請求直接失敗（模擬斷線）；times=None 表示每次都失敗"""
        hits: list = []

        def handler(route):
            if times is None or len(hits) < times:
                hits.append(route.request.url)
                route.abort("failed")
            else:
                route.continue_()

        logger.info("模擬斷線 %s（%s 次）", url_glob, "每" if times is None else times)
        self.page.route(url_glob, handler)
        return hits

    def screenshot(self) -> bytes:
        return self.page.screenshot(full_page=True)

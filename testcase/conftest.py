"""API、UI 共用的 fixture 與 hook"""
import shutil
import subprocess
from urllib.parse import urlparse

import allure
import pytest
from filelock import FileLock

from api.model.user_model import LoginRequest
from common.file_reader import ROOT_DIR, read_config, read_json
from core.rest_client import RestClient
from page_object.playwright_driver.playwright_driver import PlaywrightDriver
from service.api.honey_service import HoneyApiService
from service.api.user_service import UserApiService


@pytest.fixture(scope="session")
def get_config():
    return read_config()


@pytest.fixture(scope="session")
def get_token():
    """機密：config/token.json（不 commit）"""
    return read_json(ROOT_DIR / "config" / "token.json")


@pytest.fixture(scope="session")
def member_account(get_token):
    """測試帳號（機密，來自 config/token.json）；沒填就略過需要登入的測試"""
    if not (get_token.get("email") and get_token.get("password")):
        pytest.skip("config/token.json 沒有測試帳號")
    return LoginRequest(email=get_token["email"], password=get_token["password"])


@pytest.fixture(scope="session")
def rest_client(get_config):
    return RestClient(get_config.get("sugarbee_api", "base_url"))


@pytest.fixture(scope="session")
def user_api_service(rest_client):
    return UserApiService(rest_client)


@pytest.fixture(scope="session")
def honey_api_service(rest_client):
    return HoneyApiService(rest_client)


# ---------- 平行執行（pytest-xdist）----------

# 會改到同一份帳號資料的測試放同一組，xdist 以 --dist loadgroup 把同組排在同一個 worker 依序執行
XDIST_GROUPS = {
    # 個人資料：備份 / 還原同一份 /user/me
    "test_open_my_profile_from_nav": "my_profile",
    "test_edit_my_introduction": "my_profile",
    "test_edit_my_height": "my_profile",
    "test_my_photo_full_crud_flow": "my_profile",
    # 蜂蜜餘額：轉盤、每日一問會改變餘額，比對餘額的測試要錯開
    "test_spin_daily_free_wheel": "honey_balance",
    "test_submit_daily_answer": "honey_balance",
    "test_edit_daily_answer": "honey_balance",
    "test_type_daily_answer_without_submit": "honey_balance",
    "test_get_honey_ledger_consistent": "honey_balance",
    "test_open_honey_page": "honey_balance",
    "test_open_honey_transactions": "honey_balance",
    "test_filter_honey_transactions": "honey_balance",
    "test_open_honey_leaderboard": "honey_balance",
    "test_open_honey_store": "honey_balance",
    "test_open_honey_shop": "honey_balance",
    "test_open_shop_item_with_insufficient_honey": "honey_balance",
    "test_open_avatar_frame": "honey_balance",
    # 配對額度：按喜歡會改變額度與「我喜歡的」名單
    "test_like_candidate": "match_quota",
    "test_like_candidate_when_quota_exhausted": "match_quota",
    "test_get_interaction_quota_consistent": "match_quota",
    "test_open_likes_sent": "match_quota",
}


def pytest_collection_modifyitems(config, items):
    for item in items:
        group = XDIST_GROUPS.get(getattr(item, "originalname", item.name))
        if group:
            item.add_marker(pytest.mark.xdist_group(name=group))


@pytest.fixture(scope="session")
def account_lock():
    """跨 worker 的帳號鎖：改密碼期間不能有人登入；所有登入動作都要先拿到這把鎖"""
    lock_path = ROOT_DIR / ".auth" / "account.lock"
    lock_path.parent.mkdir(exist_ok=True)
    return FileLock(str(lock_path))


@pytest.fixture
def account_login_lock(account_lock):
    """會用測試帳號登入的測試使用：測試期間持有帳號鎖（避免碰到改密碼的空窗期）"""
    with account_lock:
        yield


@pytest.fixture(scope="session")
def member_token(user_api_service, member_account, account_lock):
    """測試帳號以 API 登入取得的 token（每個 worker 只登入一次）"""
    with account_lock:
        return user_api_service.login_with_email_and_verify(member_account)


@pytest.fixture(scope="session")
def base_url(get_config):
    """覆寫 pytest-playwright 的 base_url，page.goto 可直接用相對路徑"""
    return get_config.get("sugarbee_ui", "base_url")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, get_config):
    """依 config.ini 的 [run] 決定要不要開瀏覽器視窗；
    另外啟用假的麥克風 / 相機（錄音測試用，只在網站要求權限時才有作用）"""
    return {
        **browser_type_launch_args,
        "headless": not get_config.getboolean("run", "headed", fallback=False),
        "slow_mo": get_config.getint("run", "slow_mo", fallback=0),
        "args": [*browser_type_launch_args.get("args", []),
                 "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"],
    }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, get_config):
    """固定語系為 zh-TW，xpath 的中文文字才對得上"""
    domain = urlparse(get_config.get("sugarbee_ui", "base_url")).hostname
    lang_cookie = {
        "name": get_config.get("sugarbee_ui", "lang_cookie"),
        "value": get_config.get("sugarbee_ui", "lang"),
        "domain": domain,
        "path": "/",
    }
    return {
        **browser_context_args,
        "locale": get_config.get("sugarbee_ui", "lang"),
        "timezone_id": "Asia/Taipei",
        "viewport": {"width": 1280, "height": 720},
        "storage_state": {"cookies": [lang_cookie], "origins": []},
    }


@pytest.fixture
def driver(page):
    return PlaywrightDriver(page)


@pytest.fixture
def attach_screenshot(page):
    def _attach(name: str = "screenshot"):
        allure.attach(page.screenshot(full_page=True), name=name, attachment_type=allure.attachment_type.PNG)
    return _attach


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """失敗時自動截圖附到 allure"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            try:
                allure.attach(page.screenshot(full_page=True), name="失敗截圖",
                              attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass


def pytest_sessionfinish(session):
    """有安裝 allure CLI 就自動產生報告（保留 allure-results 歷次結果）；平行執行時只在主程序產生一次"""
    if hasattr(session.config, "workerinput"):
        return
    if shutil.which("allure"):
        subprocess.run(["allure", "generate", "allure-results", "-o", "allure-report", "--clean"],
                       cwd=ROOT_DIR, check=False)

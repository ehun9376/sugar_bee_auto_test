"""API、UI 共用的 fixture 與 hook"""
import html
import json
import os
import re
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from urllib.parse import urlparse

import allure
import pytest
from filelock import FileLock

from api.model.user_model import LoginRequest
from common.file_reader import ROOT_DIR, read_config, read_json
from core.rest_client import RestClient
from page_object.playwright_driver.playwright_driver import PlaywrightDriver
from service.api.honey_service import HoneyApiService
from service.api.site_service import SiteApiService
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

# 會改到同一份帳號資料的測試放同一組：同組共用一把檔案鎖，不論分到哪個 worker 都會依序執行。
#（不用 xdist 的 --dist loadgroup：目前 pytest 9.2 + xdist 3.8 下 loadgroup 沒有作用，同組仍會分到不同 worker）
SERIAL_GROUPS = {
    # 個人資料：備份 / 還原同一份 /user/me
    "test_open_my_profile_from_nav": "my_profile",
    "test_edit_my_introduction": "my_profile",
    "test_edit_my_height": "my_profile",
    "test_my_photo_full_crud_flow": "my_profile",
    "test_update_my_profile_field_length": "my_profile",
    "test_save_too_long_nickname": "my_profile",
    # 蜂蜜餘額：轉盤、每日一問會改變餘額，比對餘額的測試要錯開
    "test_spin_daily_free_wheel": "honey_balance",
    "test_submit_daily_answer": "honey_balance",
    "test_edit_daily_answer": "honey_balance",
    "test_type_daily_answer_without_submit": "honey_balance",
    "test_type_daily_answer_over_limit": "honey_balance",
    "test_get_honey_ledger_consistent": "honey_balance",
    "test_open_honey_page": "honey_balance",
    "test_open_honey_transactions": "honey_balance",
    "test_filter_honey_transactions": "honey_balance",
    "test_open_honey_leaderboard": "honey_balance",
    "test_open_honey_store": "honey_balance",
    "test_open_honey_shop": "honey_balance",
    "test_open_shop_item_with_insufficient_honey": "honey_balance",
    "test_open_avatar_frame": "honey_balance",
    # 滑卡：同一帳號在每個 worker 看到相同的候選人順序，略過 / 喜歡同時進行會搶到同一張卡；
    # 按喜歡也會改變額度與「我喜歡的」名單
    "test_skip_candidate": "match_swipe",
    "test_like_candidate": "match_swipe",
    "test_like_candidate_when_quota_exhausted": "match_swipe",
    "test_get_interaction_quota_consistent": "match_swipe",
    "test_open_likes_sent": "match_swipe",
}


@pytest.fixture(autouse=True)
def serial_group_lock(request):
    """同一 SERIAL_GROUPS 群組的測試互斥執行。autouse 會比其他 function fixture 先建立、最後拆除，
    所以備份 / 還原資料的 fixture 都在持有鎖的期間內執行"""
    group = SERIAL_GROUPS.get(getattr(request.node, "originalname", request.node.name))
    if not group:
        yield
        return
    lock_path = ROOT_DIR / ".auth" / f"group_{group}.lock"
    lock_path.parent.mkdir(exist_ok=True)
    with FileLock(str(lock_path)):
        yield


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
def site_client(get_config):
    """網站本身（不是 api.sugarbee.vip）"""
    return RestClient(get_config.get("sugarbee_ui", "base_url"), timeout=20)


@pytest.fixture(scope="session")
def absolute_client():
    """用完整網址請求（CDN 圖片等），base_url 為空"""
    return RestClient("", timeout=20)


@pytest.fixture(scope="session")
def site_api_service(site_client, absolute_client):
    return SiteApiService(site_client, absolute_client)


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


# ---------- allure 報告分版本 ----------
# 每次執行一個版本：allure-results/<run_id>/、allure-report/<run_id>/，allure-report/latest 指向最新版
# run_id = 開始時間（台灣時間）+ 可選的 --run-label，例如 20261202-140512_v1.2

def pytest_addoption(parser):
    parser.addoption("--run-label", default="", help="allure 報告版本標記（例如版本號 v1.2），會接在開始時間後面")


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """在 allure-pytest 讀取 --alluredir 之前，把結果資料夾改成這次的版本資料夾"""
    if not config.option.allure_report_dir or config.option.collectonly:
        return
    if hasattr(config, "workerinput"):
        run_id = config.workerinput["allure_run_id"]
    else:
        label = "".join(ch for ch in config.getoption("--run-label") if ch.isalnum() or ch in "._-")
        run_id = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y%m%d-%H%M%S") + (f"_{label}" if label else "")
    config.allure_run_id = run_id
    config.allure_results_root = config.option.allure_report_dir
    config.option.allure_report_dir = str(Path(config.option.allure_report_dir) / run_id)


@pytest.hookimpl(optionalhook=True)
def pytest_configure_node(node):
    """平行執行時把同一個 run_id 傳給每個 worker，結果才會寫進同一個版本資料夾"""
    node.workerinput["allure_run_id"] = node.config.allure_run_id


def _write_allure_environment(results_dir: Path, config) -> None:
    """報告首頁「Environment」區塊：執行編號、測試網址、git commit、worker 數"""
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT_DIR,
                            capture_output=True, text=True).stdout.strip() or "unknown"
    dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT_DIR, capture_output=True, text=True).stdout.strip()
    props = {
        "run_id": config.allure_run_id,
        "base_url": read_config().get("sugarbee_ui", "base_url"),
        "git_commit": commit + ("（含未 commit 的修改）" if dirty else ""),
        "workers": str(getattr(config.option, "numprocesses", None) or 0),
    }
    results_dir.mkdir(parents=True, exist_ok=True)
    (results_dir / "environment.properties").write_text(
        "\n".join(f"{k}={v}" for k, v in props.items()) + "\n", encoding="utf-8")


_INDEX_STYLE = """
:root { --bg:#fafafa; --fg:#1f2328; --muted:#656d76; --card:#fff; --line:#d0d7de; --pass:#1a7f37; --fail:#cf222e; --skip:#9a6700; --link:#0969da; }
@media (prefers-color-scheme: dark) { :root { --bg:#0d1117; --fg:#e6edf3; --muted:#8d96a0; --card:#161b22; --line:#30363d; --pass:#3fb950; --fail:#f85149; --skip:#d29922; --link:#4493f8; } }
body { margin:0; padding:24px 16px; background:var(--bg); color:var(--fg); font:14px/1.5 -apple-system, "PingFang TC", "Noto Sans TC", sans-serif; }
main { max-width:960px; margin:0 auto; }
h1 { font-size:20px; margin:0 0 4px; } p.hint { color:var(--muted); margin:0 0 16px; }
a { color:var(--link); text-decoration:none; } a:hover { text-decoration:underline; }
.latest { display:inline-block; margin:0 0 16px; padding:8px 14px; border:1px solid var(--line); border-radius:8px; background:var(--card); font-weight:600; }
.table-wrap { overflow-x:auto; border:1px solid var(--line); border-radius:8px; background:var(--card); }
table { width:100%; border-collapse:collapse; } th, td { padding:8px 12px; text-align:left; border-bottom:1px solid var(--line); white-space:nowrap; }
th { color:var(--muted); font-weight:600; } tr:last-child td { border-bottom:none; }
.num { text-align:right; font-variant-numeric:tabular-nums; } .pass { color:var(--pass); } .fail { color:var(--fail); } .skip { color:var(--skip); }
.tag { display:inline-block; padding:0 6px; border-radius:4px; border:1px solid var(--line); color:var(--muted); font-size:12px; }
"""


def _read_json(path: Path) -> dict | list:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _write_allure_index(report_root: Path) -> None:
    """allure-report/index.html：列出所有版本（最新在上），點進去看該版報告"""
    versions = sorted((p for p in report_root.iterdir()
                       if p.is_dir() and re.fullmatch(r"\d{8}-\d{6}(_.+)?", p.name)), reverse=True)
    if (report_root / "legacy" / "index.html").exists():
        versions.append(report_root / "legacy")
    rows = []
    for v in versions:
        stat = _read_json(v / "widgets" / "summary.json").get("statistic", {})
        env = {e.get("name"): (e.get("values") or [""])[0] for e in _read_json(v / "widgets" / "environment.json") or []}
        if v.name == "legacy":
            when, label = "改成分版本前", "累積的舊結果"
        else:
            stamp, _, label = v.name.partition("_")
            when = datetime.strptime(stamp, "%Y%m%d-%H%M%S").strftime("%Y-%m-%d %H:%M:%S")
        failed = stat.get("failed", 0) + stat.get("broken", 0)
        rows.append(
            f'<tr><td><a href="{html.escape(v.name)}/index.html">{html.escape(when)}</a></td>'
            f'<td>{f"<span class=tag>{html.escape(label)}</span>" if label else ""}</td>'
            f'<td class="num">{stat.get("total", "-")}</td><td class="num pass">{stat.get("passed", "-")}</td>'
            f'<td class="num {"fail" if failed else ""}">{failed}</td><td class="num skip">{stat.get("skipped", "-")}</td>'
            f'<td>{html.escape(env.get("git_commit", ""))}</td></tr>')
    latest = next((v for v in versions if v.name != "legacy"), None)
    latest_link = (f'<a class="latest" href="{html.escape(latest.name)}/index.html">開啟最新版本 → {html.escape(latest.name)}</a>'
                   if latest else "")
    page = f"""<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sugarbee 測試報告</title><style>{_INDEX_STYLE}</style></head>
<body><main>
<h1>Sugarbee 測試報告版本</h1>
<p class="hint">每次執行 pytest 產生一個版本，最新的在最上面。建議用 <code>allure open allure-report</code> 開啟（直接開檔案時，部分瀏覽器會卡在 Loading）。</p>
{latest_link}
<div class="table-wrap"><table>
<thead><tr><th>開始時間</th><th>標記</th><th class="num">總數</th><th class="num">通過</th><th class="num">失敗</th><th class="num">略過</th><th>git commit</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
</main></body></html>
"""
    (report_root / "index.html").write_text(page, encoding="utf-8")


def pytest_sessionfinish(session):
    """有安裝 allure CLI 就產生這一版的報告與版本清單頁；平行執行時只在主程序產生一次"""
    config = session.config
    if hasattr(config, "workerinput") or config.option.collectonly or not hasattr(config, "allure_run_id"):
        return
    results_dir = ROOT_DIR / config.option.allure_report_dir
    report_root = ROOT_DIR / "allure-report"
    report_dir = report_root / config.allure_run_id
    _write_allure_environment(results_dir, config)
    # 沿用上一版的 history，allure 的趨勢圖才看得到版本之間的變化
    latest = report_root / "latest"
    previous_history = latest / "history" if latest.exists() else report_root / "legacy" / "history"
    if previous_history.is_dir():
        shutil.copytree(previous_history, results_dir / "history", dirs_exist_ok=True)
    if shutil.which("allure"):
        subprocess.run(["allure", "generate", str(results_dir), "-o", str(report_dir), "--clean"],
                       cwd=ROOT_DIR, check=False)
        if latest.is_symlink() or latest.exists():
            latest.unlink()
        os.symlink(config.allure_run_id, latest)
        _write_allure_index(report_root)

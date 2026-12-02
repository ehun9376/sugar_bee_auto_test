"""UI 測試專用的 fixture 與測試參數"""
import pytest

from common.file_reader import ROOT_DIR, read_yaml
from page_object.locator.common_locator import StorageKey
from service.ui.login_service import LoginService
from page_object.locator.common_locator import StorageKey
from service.ui.frontend_health_service import FrontendHealthService
from service.ui.i18n_service import I18nService
from service.ui.public_page_service import PublicPageService
from service.ui.register_service import RegisterService
from service.ui.route_guard_service import RouteGuardService
from service.ui.theme_service import ThemeService

# ---------- 測試參數（yaml → pytest.param） ----------

def _ui_cases() -> dict:
    return read_yaml(ROOT_DIR / "data" / "ui_test_case.yaml")


def build_login_fail_params():
    return [pytest.param(c["email"], c["password"], c["expected_message"], id=c["id"])
            for c in _ui_cases()["ui_login_fail_cases"]]


def build_route_guard_params():
    return [pytest.param(c["member_path"], id=c["id"]) for c in _ui_cases()["ui_route_guard_cases"]]


def build_public_seo_params():
    return [pytest.param(c["path"], c["title"], c["h1"], c["canonical"], c["robots"], id=c["id"])
            for c in _ui_cases()["ui_public_seo_cases"]]


def build_not_found_params():
    return [pytest.param(c["path"], id=c["id"]) for c in _ui_cases()["ui_not_found_cases"]]


def build_footer_params():
    return [pytest.param(c["label"], c["target_path"], id=c["id"]) for c in _ui_cases()["ui_footer_cases"]]


def build_language_switch_params():
    return [pytest.param(c["current"], c["option"], c["expected_h1"], id=c["id"])
            for c in _ui_cases()["ui_language_switch_cases"]]


def build_mobile_menu_params():
    return [pytest.param(c["width"], c["height"], c["label"], c["href"], id=c["id"])
            for c in _ui_cases()["ui_mobile_menu_cases"]]


def build_third_party_login_params():
    return [pytest.param(c["provider"], c["expected_url"], id=c["id"]) for c in _ui_cases()["ui_third_party_login_cases"]]


def build_forgot_password_invalid_params():
    return [pytest.param(c["email"], c["expected_message"], id=c["id"])
            for c in _ui_cases()["ui_forgot_password_invalid_cases"]]


def build_register_invalid_params():
    return [pytest.param(c["field"], c["field_label"], c["value"], c["expected_message"], id=c["id"])
            for c in _ui_cases()["ui_register_invalid_cases"]]


def build_register_empty_params():
    return [pytest.param(c["expected_message"], id=c["id"]) for c in _ui_cases()["ui_register_empty_cases"]]


def build_blog_section_params():
    return [pytest.param(c["href"], c["title"], c["h1"], id=c["id"]) for c in _ui_cases()["ui_blog_section_cases"]]


def build_console_public_params():
    params = []
    for c in _ui_cases()["ui_console_public_cases"]:
        marks = [pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else []
        params.append(pytest.param(c["path"], id=c["id"], marks=marks))
    return params


def build_deep_link_params():
    return [pytest.param(c["member_path"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_deep_link_cases"]]


def build_public_load_budget_params():
    return [pytest.param(c["path"], c["dcl_budget_ms"], c["load_budget_ms"], id=c["id"])
            for c in _ui_cases()["ui_public_load_budget_cases"]]


def build_public_mobile_layout_params():
    return [pytest.param(c["path"], c["width"], c["height"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_public_mobile_layout_cases"]]


def build_public_english_params():
    return [pytest.param(c["path"], c["known_untranslated"], c["allowed"], id=c["id"])
            for c in _ui_cases()["ui_public_english_cases"]]


def build_article_date_params():
    return [pytest.param(c["path"], c["article_pattern"], c["timezone"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_article_date_cases"]]


def build_public_image_params():
    return [pytest.param(c["path"], c["scroll_steps"], c["step_px"], id=c["id"]) for c in _ui_cases()["ui_public_image_cases"]]


def build_public_control_name_params():
    return [pytest.param(c["path"], c["known_unnamed"], id=c["id"]) for c in _ui_cases()["ui_public_control_name_cases"]]

def build_public_web_vitals_params():
    return [pytest.param(c["path"], c["width"], c["height"], c["max_cls"], c["max_lcp_ms"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_public_web_vitals_cases"]]


def build_login_enter_params():
    return [pytest.param(c["email"], c["password"], c["expected_message"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_login_enter_cases"]]

PARAMS = {
    "test_open_public_page_within_web_vitals": ("path,width,height,max_cls,max_lcp_ms", build_public_web_vitals_params()),
    "test_submit_login_by_enter": ("email,password,expected_message", build_login_enter_params()),
    "test_open_public_page_without_broken_images": ("path,scroll_steps,step_px", build_public_image_params()),
    "test_open_public_page_with_named_controls": ("path,known_unnamed", build_public_control_name_params()),
    "test_open_page_article_dates": ("path,article_pattern,timezone", build_article_date_params()),
    "test_open_public_page_without_horizontal_scroll": ("path,width,height", build_public_mobile_layout_params()),
    "test_open_public_page_in_english": ("path,known_untranslated,allowed", build_public_english_params()),
    "test_login_after_deep_link": ("member_path", build_deep_link_params()),
    "test_open_public_page_within_budget": ("path,dcl_budget_ms,load_budget_ms", build_public_load_budget_params()),
    "test_open_public_page_without_errors": ("path", build_console_public_params()),
    "test_login_with_invalid_account": ("email,password,expected_message", build_login_fail_params()),
    "test_open_member_page_without_login": ("member_path", build_route_guard_params()),
    "test_open_public_page_seo": ("path,title,h1,canonical,robots", build_public_seo_params()),
    "test_open_not_found_page": ("path", build_not_found_params()),
    "test_open_page_from_footer": ("label,target_path", build_footer_params()),
    "test_switch_language": ("current,option,expected_h1", build_language_switch_params()),
    "test_open_page_from_mobile_menu": ("width,height,label,href", build_mobile_menu_params()),
    "test_login_with_third_party_redirect": ("provider,expected_url", build_third_party_login_params()),
    "test_request_password_reset_with_invalid_email": ("email,expected_message",
                                                       build_forgot_password_invalid_params()),
    "test_send_register_code_with_invalid_input": ("field,field_label,value,expected_message",
                                                   build_register_invalid_params()),
    "test_go_next_with_empty_register_form": ("expected_message", build_register_empty_params()),
    "test_open_blog_section": ("href,title,h1", build_blog_section_params()),
}


def pytest_generate_tests(metafunc):
    name = metafunc.function.__name__
    if name in PARAMS:
        argnames, params = PARAMS[name]
        metafunc.parametrize(argnames, params)


# ---------- 網址設定 ----------

@pytest.fixture
def landing_path(get_config):
    return get_config.get("sugarbee_ui", "landing_path")


@pytest.fixture
def login_path(get_config):
    return get_config.get("sugarbee_ui", "login_path")


@pytest.fixture
def register_path(get_config):
    return get_config.get("sugarbee_ui", "register_path")


@pytest.fixture
def member_home_path(get_config):
    return get_config.get("sugarbee_ui", "member_home_path")


@pytest.fixture
def forgot_password_path(get_config):
    return get_config.get("sugarbee_ui", "forgot_password_path")


@pytest.fixture
def blog_path(get_config):
    return get_config.get("sugarbee_ui", "blog_path")


@pytest.fixture
def blog_list_path(get_config):
    return get_config.get("sugarbee_ui", "blog_list_path")


# ---------- Service ----------

@pytest.fixture
def login_service(driver):
    return LoginService(driver)


@pytest.fixture
def public_i18n_service(driver):
    return I18nService(driver)


@pytest.fixture
def english_public_language(driver, base_url, get_config):
    """公開頁語言同時看 cookie 與 localStorage 的 sugarbee-lang，兩個都設成英文"""
    driver.set_cookie(get_config.get("sugarbee_ui", "lang_cookie"), "en", base_url)
    driver.set_local_storage_before_load({StorageKey.MEMBER_LANG: "en"})
    yield


@pytest.fixture
def article_publish_dates(site_api_service, article_pattern, timezone):
    """前置：用 API 取得每篇文章的發佈日期（JSON-LD datePublished 換算成指定時區）"""
    return site_api_service.get_blog_article_publish_dates_and_verify(article_pattern, timezone)


@pytest.fixture
def frontend_health_service(driver):
    return FrontendHealthService(driver)


@pytest.fixture
def public_page_service(driver):
    return PublicPageService(driver)


@pytest.fixture
def register_service(driver):
    return RegisterService(driver)


@pytest.fixture
def route_guard_service(driver):
    return RouteGuardService(driver)


@pytest.fixture
def theme_service(driver):
    return ThemeService(driver)


# ---------- 前置作業 ----------

@pytest.fixture
def invalid_token(driver, login_path):
    """在 localStorage 塞一個無效的 userToken（需先在同網域頁面才能寫入）"""
    driver.goto(login_path)
    driver.set_local_storage(StorageKey.USER_TOKEN, "test_invalid_token")
    yield

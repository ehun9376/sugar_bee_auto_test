"""API 測試專用的 fixture 與測試參數"""
import pytest

from common.file_reader import ROOT_DIR, read_yaml
from service.api.auth_check_service import AuthCheckApiService
from service.api.security_service import SecurityApiService

# ---------- 測試參數（yaml → pytest.param） ----------

def _api_cases() -> dict:
    return read_yaml(ROOT_DIR / "data" / "api_test_case.yaml")


def build_robots_params():
    return [pytest.param(c["disallow"], c["sitemap_url"], id=c["id"]) for c in _api_cases()["api_robots_cases"]]


def build_sitemap_params():
    return [pytest.param(c["min_count"], c["required_urls"], c["forbidden_prefixes"], id=c["id"])
            for c in _api_cases()["api_sitemap_cases"]]


def build_manifest_params():
    return [pytest.param(c["start_url"], c["display"], c["icon_sizes"], id=c["id"])
            for c in _api_cases()["api_manifest_cases"]]


def build_page_link_params():
    return [pytest.param(c["known_broken"], id=c["id"]) for c in _api_cases()["api_page_link_cases"]]


def build_unauthorized_params():
    return [pytest.param(c["endpoint"], c["fake_token"], c["no_token_status"], c["fake_token_status"], id=c["id"])
            for c in _api_cases()["api_unauthorized_cases"]]


def build_contract_params():
    return [pytest.param(c["endpoint"], id=c["id"]) for c in _api_cases()["api_contract_cases"]]


def build_security_header_params():
    return [pytest.param(c["target"], c["path"], c["required"], c["known_missing"], c["known_leaky"], id=c["id"])
            for c in _api_cases()["api_security_header_cases"]]


def build_cors_params():
    return [pytest.param(c["origin"], c["allowed"], id=c["id"]) for c in _api_cases()["api_cors_cases"]]


def build_token_claim_params():
    return [pytest.param(c["max_days"], c["allowed_algs"], id=c["id"]) for c in _api_cases()["api_token_claim_cases"]]


def build_blog_seo_params():
    return [pytest.param(c["article_pattern"], c["min_count"], c["required_og"], c["article_types"], id=c["id"])
            for c in _api_cases()["api_blog_seo_cases"]]


def build_redirect_params():
    return [pytest.param(c["url"], c["expected_final"], c["statuses"], c["max_hops"], id=c["id"])
            for c in _api_cases()["api_redirect_cases"]]


def build_html_cache_params():
    return [pytest.param(c["path"], id=c["id"]) for c in _api_cases()["api_html_cache_cases"]]


def build_static_cache_params():
    return [pytest.param(c["path"], c["min_max_age"], c["sample"], id=c["id"]) for c in _api_cases()["api_static_cache_cases"]]


def build_profile_length_params():
    return [pytest.param(c["field"], c["length"], c["accepted"], c["expectation"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _api_cases()["api_profile_length_cases"]]


PARAMS = {
    "test_update_my_profile_field_length": ("field,length,accepted,expectation", build_profile_length_params()),
    "test_follow_redirect": ("url,expected_final,statuses,max_hops", build_redirect_params()),
    "test_get_html_cache_header": ("path", build_html_cache_params()),
    "test_get_static_asset_cache_headers": ("path,min_max_age,sample", build_static_cache_params()),
    "test_open_all_blog_articles_seo": ("article_pattern,min_count,required_og,article_types", build_blog_seo_params()),
    "test_get_member_api_matching_contract": ("endpoint", build_contract_params()),
    "test_get_security_headers": ("target,path,required,known_missing,known_leaky", build_security_header_params()),
    "test_preflight_cors": ("origin,allowed", build_cors_params()),
    "test_get_token_claims": ("max_days,allowed_algs", build_token_claim_params()),
    "test_get_robots": ("disallow,sitemap_url", build_robots_params()),
    "test_get_sitemap": ("min_count,required_urls,forbidden_prefixes", build_sitemap_params()),
    "test_open_all_sitemap_urls": ("min_count,required_urls,forbidden_prefixes", build_sitemap_params()),
    "test_get_manifest": ("start_url,display,icon_sizes", build_manifest_params()),
    "test_open_all_page_links": ("known_broken", build_page_link_params()),
    "test_access_member_api_without_valid_token": ("endpoint,fake_token,no_token_status,fake_token_status",
                                                   build_unauthorized_params()),
}


def pytest_generate_tests(metafunc):
    name = metafunc.function.__name__
    if name in PARAMS:
        argnames, params = PARAMS[name]
        metafunc.parametrize(argnames, params)


# ---------- Service ----------

# site_client、absolute_client、site_api_service 在 testcase/conftest.py（API、UI 共用）


@pytest.fixture(scope="session")
def auth_check_api_service(rest_client):
    return AuthCheckApiService(rest_client)


@pytest.fixture
def daily_login_claimed(member_token, account_lock):
    """整個 session 一開始就用 API 登入過（member_token），今天的每日登入獎勵已領取；
    測試期間持有帳號鎖（會再登入一次）"""
    with account_lock:
        yield member_token


@pytest.fixture(scope="session")
def security_api_service(site_client, rest_client):
    return SecurityApiService(site_client, rest_client)


@pytest.fixture
def my_user_id(user_api_service, member_token):
    return user_api_service.get_my_profile_and_verify(member_token).id


@pytest.fixture
def my_profile_backup(user_api_service, member_token):
    """前置：用 API 備份個人資料；測完用 API 整包還原並確認一致"""
    original = user_api_service.get_my_profile_and_verify(member_token)
    yield original
    user_api_service.restore_my_profile_and_verify(member_token, original)

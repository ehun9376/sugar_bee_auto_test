"""會員區（需登入）UI 測試：登入用 API 當前置作業，token 寫進 .auth/ 的 storage_state"""
import json
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from common.data_util import unique_name
from api.model.user_model import LoginRequest
from common.file_reader import ROOT_DIR, read_yaml
from page_object.locator.common_locator import StorageKey
from page_object.playwright_driver.playwright_driver import PlaywrightDriver
from service.api.coupon_service import CouponApiService
from service.api.match_service import MatchApiService
from service.api.daily_question_service import DailyQuestionApiService
from service.api.post_service import PostApiService
from service.api.purchase_service import PurchaseApiService
from service.ui.account_record_service import AccountRecordService
from service.ui.account_security_service import AccountSecurityService
from service.ui.account_setting_service import AccountSettingService
from service.ui.chat_service import ChatService
from service.ui.daily_question_service import DailyQuestionService
from service.ui.i18n_service import I18nService
from service.ui.honey_service import HoneyService
from service.ui.match_service import MatchService
from service.ui.member_header_service import MemberHeaderService
from service.ui.member_home_service import MemberHomeService
from service.ui.misc_page_service import MiscPageService
from service.ui.notification_prompt_service import NotificationPromptService
from service.ui.notify_service import NotifyService
from service.ui.plan_service import PlanService
from service.ui.profile_service import ProfileService
from service.ui.session_service import SessionService
from service.ui.setting_image_service import SettingImageService
from service.ui.voice_intro_service import VoiceIntroService
from service.ui.wish_service import WishService

# ---------- 測試參數（yaml → pytest.param） ----------

def _ui_cases() -> dict:
    return read_yaml(ROOT_DIR / "data" / "ui_test_case.yaml")


def build_match_tab_params():
    return [pytest.param(c["tab_name"], c["tab_path"], id=c["id"]) for c in _ui_cases()["ui_match_tab_cases"]]


def build_intro_edit_params():
    return [pytest.param(unique_name(c["intro_prefix"]), id=c["id"]) for c in _ui_cases()["ui_intro_edit_cases"]]


def build_font_size_params():
    return [pytest.param(c["label"], c["storage_value"], id=c["id"]) for c in _ui_cases()["ui_font_size_cases"]]


def build_language_params():
    return [pytest.param(c["label"], c["expected_title"], id=c["id"]) for c in _ui_cases()["ui_language_cases"]]


def build_notify_params():
    return [pytest.param(c["expected_title"], id=c["id"]) for c in _ui_cases()["ui_notify_cases"]]


def build_honey_section_params():
    return [pytest.param(c["label"], c["section_path"], id=c["id"]) for c in _ui_cases()["ui_honey_section_cases"]]


def build_honey_transaction_filter_params():
    return [pytest.param(c["label"], c["direction"], id=c["id"])
            for c in _ui_cases()["ui_honey_transaction_filter_cases"]]


def build_chat_search_params():
    return [pytest.param(unique_name(c["keyword_prefix"]), id=c["id"]) for c in _ui_cases()["ui_chat_search_cases"]]


def build_plan_option_params():
    return [pytest.param(c["duration"], c["price"], c["period"], id=c["id"])
            for c in _ui_cases()["ui_plan_option_cases"]]


def build_plan_durations_params():
    """所有方案的期間文字合成一筆，給「進入方案頁」一次確認全部方案"""
    return [pytest.param([c["duration"] for c in _ui_cases()["ui_plan_option_cases"]], id="all_plans")]


def build_black_card_params():
    return [pytest.param(c["price_text"], id=c["id"]) for c in _ui_cases()["ui_black_card_cases"]]


def build_notification_dismiss_params():
    return [pytest.param(c["dismiss_days"], id=c["id"]) for c in _ui_cases()["ui_notification_dismiss_cases"]]


def build_daily_question_day_params():
    return [pytest.param(c["label"], c["day_index"], id=c["id"]) for c in _ui_cases()["ui_daily_question_day_cases"]]


def build_daily_answer_params():
    return [pytest.param(unique_name(c["answer_prefix"]), id=c["id"]) for c in _ui_cases()["ui_daily_answer_cases"]]


def build_daily_answer_submit_params():
    return [pytest.param(c["answers"], c["visibility_label"], c["visibility_note"], id=c["id"])
            for c in _ui_cases()["ui_daily_answer_submit_cases"]]


def build_retired_route_params():
    return [pytest.param(c["retired_path"], c["target_path"], id=c["id"]) for c in _ui_cases()["ui_retired_route_cases"]]


def build_honey_shop_params():
    return [pytest.param(c["items"], id=c["id"]) for c in _ui_cases()["ui_honey_shop_cases"]]


def build_avatar_frame_params():
    return [pytest.param(c["frame_name"], id=c["id"]) for c in _ui_cases()["ui_avatar_frame_cases"]]


def build_angel_card_params():
    return [pytest.param(c["price_text"], id=c["id"]) for c in _ui_cases()["ui_angel_card_cases"]]


def build_real_verify_params():
    return [pytest.param(c["prefix"], c["digits"], id=c["id"]) for c in _ui_cases()["ui_real_verify_cases"]]


def build_guide_params():
    return [pytest.param(c["heading"], id=c["id"]) for c in _ui_cases()["ui_guide_cases"]]


def build_password_invalid_params():
    return [pytest.param(c["old_password"], c["new_password"], c["confirm_password"], c["expected_message"], id=c["id"])
            for c in _ui_cases()["ui_password_invalid_cases"]]


def build_email_invalid_params():
    return [pytest.param(c["email"], c["expected_message"], id=c["id"]) for c in _ui_cases()["ui_email_invalid_cases"]]


def build_nearby_location_params():
    return [pytest.param(c["latitude"], c["longitude"], c["check_count"], id=c["id"])
            for c in _ui_cases()["ui_nearby_location_cases"]]


def build_avatar_menu_params():
    return [pytest.param(c["label"], c["target_path"], id=c["id"]) for c in _ui_cases()["ui_avatar_menu_cases"]]


def build_avatar_menu_status_params():
    return [pytest.param(c["plan_status"], id=c["id"]) for c in _ui_cases()["ui_avatar_menu_status_cases"]]


def build_password_change_params():
    return [pytest.param(c["temp_suffix"], c["expected_message"], id=c["id"])
            for c in _ui_cases()["ui_password_change_cases"]]


def build_height_edit_params():
    return [pytest.param(c["delta"], id=c["id"]) for c in _ui_cases()["ui_height_edit_cases"]]


def build_email_notification_params():
    return [pytest.param(c["restore_allow"], id=c["id"]) for c in _ui_cases()["ui_email_notification_cases"]]


def build_honey_task_params():
    return [pytest.param(c["label"], c["target_path"], id=c["id"]) for c in _ui_cases()["ui_honey_task_cases"]]


def build_onboarding_params():
    return [pytest.param(c["total"], id=c["id"]) for c in _ui_cases()["ui_onboarding_cases"]]


def build_phone_invalid_params():
    return [pytest.param(c["phone"], c["expected_message"], id=c["id"]) for c in _ui_cases()["ui_phone_invalid_cases"]]


def build_ended_event_params():
    return [pytest.param(c["event_path"], c["heading"], c["ended_message"], id=c["id"])
            for c in _ui_cases()["ui_ended_event_cases"]]


def build_line_binding_params():
    return [pytest.param(c["authorize_url"], c["expected_params"], id=c["id"]) for c in _ui_cases()["ui_line_binding_cases"]]


def build_black_card_only_params():
    return [pytest.param(c["path"], c["redirect_path"], id=c["id"]) for c in _ui_cases()["ui_black_card_only_cases"]]


def build_auth_error_params():
    return [pytest.param(c["status"], c["body"], c["preserved"], id=c["id"]) for c in _ui_cases()["ui_auth_error_cases"]]


def build_network_glitch_params():
    return [pytest.param(c["fail_times"], id=c["id"]) for c in _ui_cases()["ui_network_glitch_cases"]]


def build_insufficient_honey_params():
    return [pytest.param(c["name"], c["cost"], id=c["id"]) for c in _ui_cases()["ui_insufficient_honey_cases"]]


def build_console_member_params():
    params = []
    for c in _ui_cases()["ui_console_member_cases"]:
        marks = [pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else []
        params.append(pytest.param(c["path"], id=c["id"], marks=marks))
    return params


def build_photo_crud_params():
    return [pytest.param(str(ROOT_DIR / c["file"]), c["max_photos"], id=c["id"]) for c in _ui_cases()["ui_photo_crud_cases"]]


def build_voice_record_params():
    return [pytest.param(c["seconds"], id=c["id"]) for c in _ui_cases()["ui_voice_record_cases"]]


def build_english_ui_params():
    return [pytest.param(c["path"], c["known_untranslated"], c["allowed"], id=c["id"])
            for c in _ui_cases()["ui_english_ui_cases"]]


def build_mobile_nav_params():
    return [pytest.param(c["width"], c["height"], c["label"], c["target"], id=c["id"])
            for c in _ui_cases()["ui_mobile_nav_cases"]]


def build_guest_page_params():
    return [pytest.param(c["guest_path"], id=c["id"]) for c in _ui_cases()["ui_guest_page_cases"]]


def build_font_size_persist_params():
    return [pytest.param(c["label"], c["storage_value"], id=c["id"]) for c in _ui_cases()["ui_font_size_persist_cases"]]


def build_language_persist_params():
    return [pytest.param(c["label"], c["expected_title"], id=c["id"]) for c in _ui_cases()["ui_language_persist_cases"]]


def build_member_load_budget_params():
    return [pytest.param(c["path"], c["dcl_budget_ms"], c["load_budget_ms"], id=c["id"])
            for c in _ui_cases()["ui_member_load_budget_cases"]]


def build_member_mobile_layout_params():
    return [pytest.param(c["path"], c["width"], c["height"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_member_mobile_layout_cases"]]


def build_infinite_scroll_params():
    return [pytest.param(c["scroll_times"], c["scroll_px"], c["min_new_cards"], id=c["id"])
            for c in _ui_cases()["ui_infinite_scroll_cases"]]


def build_member_control_name_params():
    return [pytest.param(c["path"], c["known_unnamed"], id=c["id"]) for c in _ui_cases()["ui_member_control_name_cases"]]

def build_member_web_vitals_params():
    return [pytest.param(c["path"], c["width"], c["height"], c["max_cls"], c["max_lcp_ms"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_member_web_vitals_cases"]]


def build_daily_answer_limit_params():
    return [pytest.param(c["max_len"], c["over_by"], id=c["id"]) for c in _ui_cases()["ui_daily_answer_limit_cases"]]


def build_multi_tab_logout_params():
    return [pytest.param(c["other_tab_path"], id=c["id"]) for c in _ui_cases()["ui_multi_tab_logout_cases"]]

def build_nickname_too_long_params():
    return [pytest.param(c["length"], c["expected_title"], c["forbidden_fragments"], id=c["id"],
                         marks=[pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else [])
            for c in _ui_cases()["ui_nickname_too_long_cases"]]


PARAMS = {
    "test_save_too_long_nickname": ("length,expected_title,forbidden_fragments", build_nickname_too_long_params()),
    "test_open_member_page_within_web_vitals": ("path,width,height,max_cls,max_lcp_ms", build_member_web_vitals_params()),
    "test_type_daily_answer_over_limit": ("max_len,over_by", build_daily_answer_limit_params()),
    "test_logout_in_one_tab": ("other_tab_path", build_multi_tab_logout_params()),
    "test_open_member_page_with_named_controls": ("path,known_unnamed", build_member_control_name_params()),
    "test_open_member_page_without_horizontal_scroll": ("path,width,height", build_member_mobile_layout_params()),
    "test_scroll_home_candidates": ("scroll_times,scroll_px,min_new_cards", build_infinite_scroll_params()),
    "test_open_guest_page_when_logged_in": ("guest_path", build_guest_page_params()),
    "test_change_font_size_keep_after_reload": ("label,storage_value", build_font_size_persist_params()),
    "test_change_language_keep_after_reload": ("label,expected_title", build_language_persist_params()),
    "test_open_member_page_within_budget": ("path,dcl_budget_ms,load_budget_ms", build_member_load_budget_params()),
    "test_open_member_page_without_errors": ("path", build_console_member_params()),
    "test_switch_match_tab": ("tab_name,tab_path", build_match_tab_params()),
    "test_edit_my_introduction": ("new_intro", build_intro_edit_params()),
    "test_change_font_size": ("label,storage_value", build_font_size_params()),
    "test_change_language": ("label,expected_title", build_language_params()),
    "test_open_notifications": ("expected_title", build_notify_params()),
    "test_open_honey_section": ("label,section_path", build_honey_section_params()),
    "test_filter_honey_transactions": ("label,direction", build_honey_transaction_filter_params()),
    "test_search_chat_with_no_match": ("keyword", build_chat_search_params()),
    "test_open_plan_page_from_nav": ("durations", build_plan_durations_params()),
    "test_select_plan_option": ("duration,price,period", build_plan_option_params()),
    "test_open_black_card_detail": ("price_text", build_black_card_params()),
    "test_dismiss_notification_prompt": ("dismiss_days", build_notification_dismiss_params()),
    "test_switch_daily_question_day": ("label,day_index", build_daily_question_day_params()),
    "test_type_daily_answer_without_submit": ("answer", build_daily_answer_params()),
    "test_submit_daily_answer": ("answers,visibility_label,visibility_note", build_daily_answer_submit_params()),
    "test_edit_daily_answer": ("answers,visibility_label,visibility_note", build_daily_answer_submit_params()),
    "test_open_retired_route": ("retired_path,target_path", build_retired_route_params()),
    "test_open_honey_shop": ("items", build_honey_shop_params()),
    "test_open_avatar_frame": ("frame_name", build_avatar_frame_params()),
    "test_open_angel_card_detail": ("price_text", build_angel_card_params()),
    "test_open_real_verify": ("prefix,digits", build_real_verify_params()),
    "test_open_guide": ("heading", build_guide_params()),
    "test_change_password_with_invalid_input": ("old_password,new_password,confirm_password,expected_message",
                                                build_password_invalid_params()),
    "test_send_email_code_with_invalid_email": ("email,expected_message", build_email_invalid_params()),
    "test_change_password_full_flow": ("temp_suffix,expected_message", build_password_change_params()),
    "test_edit_my_height": ("delta", build_height_edit_params()),
    "test_open_honey_task": ("label,target_path", build_honey_task_params()),
    "test_go_through_onboarding": ("total", build_onboarding_params()),
    "test_send_phone_code_with_invalid_phone": ("phone,expected_message", build_phone_invalid_params()),
    "test_open_ended_event": ("event_path,heading,ended_message", build_ended_event_params()),
    "test_open_line_binding": ("authorize_url,expected_params", build_line_binding_params()),
    "test_open_black_card_only_page": ("path,redirect_path", build_black_card_only_params()),
    "test_force_logout_on_auth_error": ("status,body,preserved", build_auth_error_params()),
    "test_my_photo_full_crud_flow": ("photo_file,max_photos", build_photo_crud_params()),
    "test_record_voice_intro_without_submit": ("seconds", build_voice_record_params()),
    "test_open_member_page_in_english": ("path,known_untranslated,allowed", build_english_ui_params()),
    "test_open_page_from_mobile_nav": ("width,height,label,target", build_mobile_nav_params()),
    "test_open_shop_item_with_insufficient_honey": ("name,cost", build_insufficient_honey_params()),
    "test_recover_from_network_glitch": ("fail_times", build_network_glitch_params()),
    "test_toggle_email_notification": ("restore_allow", build_email_notification_params()),
    "test_open_nearby_tab_with_location": ("latitude,longitude,check_count", build_nearby_location_params()),
    "test_open_page_from_avatar_menu": ("label,target_path", build_avatar_menu_params()),
    "test_open_avatar_menu": ("plan_status", build_avatar_menu_status_params()),
}


def pytest_generate_tests(metafunc):
    name = metafunc.function.__name__
    if name in PARAMS:
        argnames, params = PARAMS[name]
        metafunc.parametrize(argnames, params)


# ---------- 登入狀態 ----------

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, base_url, member_token, worker_id):
    """沿用上層設定（語系 cookie 等），再加上 API 登入取得的 userToken。
    開瀏覽器視窗時通知權限是「尚未決定」，會跳出「開啟即時通知」擋住操作，
    所以預先寫入「稍後再說」的暫停時間（7 天後）；通知視窗本身另由 notification_permission_undecided 測試。"""
    dismissed_until = int(time.time() * 1000) + 7 * 24 * 60 * 60 * 1000
    # 每天第一次進會員區會跳「每日幸運轉盤」視窗擋住操作，預先寫入「今天已跳過」（台灣日期）；
    # 轉盤本身另由 test_spin_daily_free_wheel 測試
    today = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d")
    state = {
        "cookies": browser_context_args["storage_state"]["cookies"],
        "origins": [{"origin": base_url, "localStorage": [
            {"name": StorageKey.USER_TOKEN, "value": member_token.value},
            {"name": StorageKey.NOTIF_PROMPT_DISMISSED_UNTIL, "value": str(dismissed_until)},
            {"name": StorageKey.DAILY_WHEEL_DISMISSED_DATE, "value": today},
            {"name": StorageKey.DAILY_CHAT_GUIDE_SHOWN, "value": today},
        ]}],
    }
    state_path = ROOT_DIR / ".auth" / f"member_{worker_id}.json"  # 平行執行時每個 worker 各一份
    state_path.parent.mkdir(exist_ok=True)
    state_path.write_text(json.dumps(state), encoding="utf-8")
    return {**browser_context_args, "storage_state": str(state_path)}


# ---------- 網址設定 ----------

@pytest.fixture
def match_path(get_config):
    return get_config.get("sugarbee_ui", "match_path")


@pytest.fixture
def matches_path(get_config):
    return get_config.get("sugarbee_ui", "matches_path")


@pytest.fixture
def liked_me_path(get_config):
    return get_config.get("sugarbee_ui", "liked_me_path")


@pytest.fixture
def likes_sent_path(get_config):
    return get_config.get("sugarbee_ui", "likes_sent_path")


@pytest.fixture
def profile_path(get_config):
    return get_config.get("sugarbee_ui", "profile_path")


@pytest.fixture
def setting_intro_path(get_config):
    return get_config.get("sugarbee_ui", "setting_intro_path")


@pytest.fixture
def account_setting_path(get_config):
    return get_config.get("sugarbee_ui", "account_setting_path")


@pytest.fixture
def notify_path(get_config):
    return get_config.get("sugarbee_ui", "notify_path")


@pytest.fixture
def honey_path(get_config):
    return get_config.get("sugarbee_ui", "honey_path")


@pytest.fixture
def honey_transactions_path(get_config):
    return get_config.get("sugarbee_ui", "honey_transactions_path")


@pytest.fixture
def honey_leaderboard_path(get_config):
    return get_config.get("sugarbee_ui", "honey_leaderboard_path")


@pytest.fixture
def wish_path(get_config):
    return get_config.get("sugarbee_ui", "wish_path")


@pytest.fixture
def chat_path(get_config):
    return get_config.get("sugarbee_ui", "chat_path")


@pytest.fixture
def plan_path(get_config):
    return get_config.get("sugarbee_ui", "plan_path")


@pytest.fixture
def black_card_path(get_config):
    return get_config.get("sugarbee_ui", "black_card_path")


@pytest.fixture
def referral_path(get_config):
    return get_config.get("sugarbee_ui", "referral_path")


@pytest.fixture
def coupons_path(get_config):
    return get_config.get("sugarbee_ui", "coupons_path")


@pytest.fixture
def purchase_record_path(get_config):
    return get_config.get("sugarbee_ui", "purchase_record_path")


@pytest.fixture
def block_path(get_config):
    return get_config.get("sugarbee_ui", "block_path")


@pytest.fixture
def daily_question_path(get_config):
    return get_config.get("sugarbee_ui", "daily_question_path")


@pytest.fixture
def setting_profile_path(get_config):
    return get_config.get("sugarbee_ui", "setting_profile_path")


@pytest.fixture
def onboarding_path(get_config):
    return get_config.get("sugarbee_ui", "onboarding_path")


@pytest.fixture
def phone_verify_path(get_config):
    return get_config.get("sugarbee_ui", "phone_verify_path")


@pytest.fixture
def setting_line_path(get_config):
    return get_config.get("sugarbee_ui", "setting_line_path")


@pytest.fixture
def honey_wheel_path(get_config):
    return get_config.get("sugarbee_ui", "honey_wheel_path")


@pytest.fixture
def setting_image_path(get_config):
    return get_config.get("sugarbee_ui", "setting_image_path")


@pytest.fixture
def setting_voice_path(get_config):
    return get_config.get("sugarbee_ui", "setting_voice_path")


@pytest.fixture
def honey_store_path(get_config):
    return get_config.get("sugarbee_ui", "honey_store_path")


@pytest.fixture
def honey_shop_path(get_config):
    return get_config.get("sugarbee_ui", "honey_shop_path")


@pytest.fixture
def avatar_frame_path(get_config):
    return get_config.get("sugarbee_ui", "avatar_frame_path")


@pytest.fixture
def angel_card_path(get_config):
    return get_config.get("sugarbee_ui", "angel_card_path")


@pytest.fixture
def real_verify_path(get_config):
    return get_config.get("sugarbee_ui", "real_verify_path")


@pytest.fixture
def guide_path(get_config):
    return get_config.get("sugarbee_ui", "guide_path")


@pytest.fixture
def password_path(get_config):
    return get_config.get("sugarbee_ui", "password_path")


@pytest.fixture
def email_verify_path(get_config):
    return get_config.get("sugarbee_ui", "email_verify_path")


# ---------- Service ----------

@pytest.fixture
def member_home_service(driver):
    return MemberHomeService(driver)


@pytest.fixture
def match_service(driver):
    return MatchService(driver)


@pytest.fixture
def profile_service(driver):
    return ProfileService(driver)


@pytest.fixture
def account_setting_service(driver):
    return AccountSettingService(driver)


@pytest.fixture
def notify_service(driver):
    return NotifyService(driver)


@pytest.fixture
def honey_service(driver):
    return HoneyService(driver)


@pytest.fixture
def wish_service(driver):
    return WishService(driver)


@pytest.fixture
def chat_service(driver):
    return ChatService(driver)


@pytest.fixture
def plan_service(driver):
    return PlanService(driver)


@pytest.fixture
def notification_prompt_service(driver):
    return NotificationPromptService(driver)


@pytest.fixture
def account_security_service(driver):
    return AccountSecurityService(driver)


@pytest.fixture
def misc_page_service(driver):
    return MiscPageService(driver)


@pytest.fixture
def password_accounts(user_api_service, member_account, temp_suffix, account_lock):
    """真的改密碼用：回傳 (原帳密, 臨時帳密)；測完一定用 API 改回原密碼並確認能登入。
    全程持有帳號鎖，平行執行時其他 worker 會等改回原密碼後才登入"""
    temp = LoginRequest(email=member_account.email, password=member_account.password + temp_suffix)
    with account_lock:
        yield member_account, temp
        user_api_service.restore_password_and_verify(member_account, temp)


@pytest.fixture
def restore_email_notification(user_api_service, member_token, restore_allow):
    """測完用 API 把電子郵件通知設回 restore_allow（後端沒有 GET，無法備份原值）"""
    yield
    user_api_service.set_email_notification_and_verify(member_token, restore_allow)


@pytest.fixture(scope="session")
def match_api_service(rest_client):
    return MatchApiService(rest_client)


@pytest.fixture
def likes_sent_users(match_api_service, member_token):
    users = match_api_service.get_likes_sent_and_verify(member_token)
    if not users:
        pytest.skip("「我喜歡的」是空的，沒有名單可比對")
    return users


@pytest.fixture
def matches_count(match_api_service, member_token):
    return match_api_service.get_matches_count_and_verify(member_token)


@pytest.fixture
def liked_me_count(match_api_service, member_token):
    return match_api_service.get_liked_me_count_and_verify(member_token)


@pytest.fixture
def session_service(driver):
    return SessionService(driver)


_USER_ME_GLOB = "**/api.sugarbee.vip/user/me"


@pytest.fixture
def auth_error_on_user_me(driver, status, body, preserved):
    """在網站程式執行前寫入要保留的偏好設定，並讓 /user/me 回指定的認證錯誤
    （只在瀏覽器端攔截，真實 token 不受影響）"""
    driver.set_local_storage_before_load(preserved)
    yield driver.mock_response(_USER_ME_GLOB, status, body)


@pytest.fixture
def network_glitch_on_user_me(driver, fail_times):
    """讓 /user/me 前 fail_times 次直接斷線"""
    yield driver.abort_request(_USER_ME_GLOB, times=fail_times)


@pytest.fixture
def insufficient_honey(honey_status, cost):
    """蜂蜜餘額必須小於道具價格，否則略過（避免哪天餘額變多時真的扣到蜂蜜）"""
    if honey_status.honey_balance >= cost:
        pytest.skip(f"餘額 {honey_status.honey_balance} 已足夠兌換 {cost}，略過以免誤扣蜂蜜")
    return honey_status.honey_balance


@pytest.fixture
def free_wheel_available(honey_api_service, member_token):
    """今天還能免費抽才執行，回傳抽之前的餘額（付費重抽不在測試範圍）"""
    wheel = honey_api_service.get_wheel_status_and_verify(member_token)
    if not wheel.free_available:
        pytest.skip("今天的免費轉盤已經抽過，明天再跑")
    return wheel.honey_balance


@pytest.fixture
def setting_image_service(driver):
    return SettingImageService(driver)


@pytest.fixture
def photo_slot(user_api_service, member_token, max_photos):
    """回傳 (原本照片數, 要上傳的空格編號)；測完確認照片數回到原本數量
    （刪除 API 的參數尚未確認，無法自動清掉，失敗時需手動到 /app/settingimage 刪除多出的照片）"""
    original = user_api_service.get_my_photo_count_and_verify(member_token)
    if original >= max_photos:
        pytest.skip(f"照片已滿 {max_photos} 張，沒有空格可測")
    yield original, original + 1
    user_api_service.get_my_photo_count_is_and_verify(member_token, original)


@pytest.fixture
def voice_intro_service(driver):
    return VoiceIntroService(driver)


@pytest.fixture
def microphone_granted(page, base_url):
    """授權麥克風（瀏覽器已用假裝置啟動，錄到的是測試音）"""
    page.context.grant_permissions(["microphone"], origin=base_url)
    yield


@pytest.fixture
def i18n_service(driver):
    return I18nService(driver)


@pytest.fixture
def english_language(driver):
    """在網站程式執行前把會員區語言設為英文（會員區用 localStorage 的 sugarbee-lang）"""
    driver.set_local_storage_before_load({StorageKey.MEMBER_LANG: "en"})
    yield


@pytest.fixture
def second_tab(page):
    """同一個瀏覽器（共用 localStorage）的第二個分頁"""
    other = page.context.new_page()
    yield PlaywrightDriver(other)
    other.close()


@pytest.fixture
def honey_packs(honey_api_service, member_token):
    return honey_api_service.get_honey_packs_and_verify(member_token)


@pytest.fixture
def member_header_service(driver):
    return MemberHeaderService(driver)


@pytest.fixture
def account_record_service(driver):
    return AccountRecordService(driver)


@pytest.fixture
def daily_question_service(driver):
    return DailyQuestionService(driver)


@pytest.fixture(scope="session")
def coupon_api_service(rest_client):
    return CouponApiService(rest_client)


@pytest.fixture(scope="session")
def purchase_api_service(rest_client):
    return PurchaseApiService(rest_client)


@pytest.fixture(scope="session")
def daily_question_api_service(rest_client):
    return DailyQuestionApiService(rest_client)


# ---------- 前置作業：帳號紀錄、每日一問（只讀，取 API 資料當 UI 驗證的預期值） ----------

@pytest.fixture
def view_history_summary(user_api_service, member_token):
    return user_api_service.get_view_history_summary_and_verify(member_token)


@pytest.fixture
def is_free_member(view_history_summary):
    return view_history_summary.tier == "free"


@pytest.fixture
def free_member(is_free_member):
    if not is_free_member:
        pytest.skip("帳號不是免費會員，選單方案文字不同")


@pytest.fixture
def location_granted(page, base_url, latitude, longitude):
    """授權定位並設定模擬位置（latitude / longitude 由 yaml 帶入）"""
    page.context.grant_permissions(["geolocation"], origin=base_url)
    page.context.set_geolocation({"latitude": latitude, "longitude": longitude})
    yield


@pytest.fixture
def fresh_member_session(driver, user_api_service, member_account, login_path, account_lock):
    """登出測試專用：另外用 API 登入取得新 token 換掉共用 token，避免登出影響其他測試"""
    with account_lock:
        token = user_api_service.login_with_email_and_verify(member_account)
    driver.goto(login_path)
    driver.set_local_storage(StorageKey.USER_TOKEN, token.value)
    yield


@pytest.fixture
def referral_stats(user_api_service, member_token):
    return user_api_service.get_my_referral_stats_and_verify(member_token)


@pytest.fixture
def my_coupons(coupon_api_service, member_token):
    coupons = coupon_api_service.get_my_coupons_and_verify(member_token)
    if not coupons:
        pytest.skip("這個帳號沒有折扣券，無法比對")
    return coupons


@pytest.fixture
def purchase_count(purchase_api_service, member_token):
    return purchase_api_service.get_my_purchase_count_and_verify(member_token)


@pytest.fixture
def no_purchase_record(purchase_count):
    if purchase_count > 0:
        pytest.skip(f"已有 {purchase_count} 筆購買記錄，沒有「前往方案頁」的空狀態")


@pytest.fixture
def blacklist_count(user_api_service, member_token):
    return user_api_service.get_my_blacklist_count_and_verify(member_token)


@pytest.fixture
def recent_daily_questions(daily_question_api_service, member_token):
    return daily_question_api_service.get_recent_daily_questions_and_verify(member_token)


@pytest.fixture
def today_question_unanswered(recent_daily_questions):
    if recent_daily_questions[0].my_answer is not None:
        pytest.skip("今天的每日一問已經回答過，沒有輸入框")


@pytest.fixture
def today_my_answer(recent_daily_questions):
    """今天自己的回答；還沒回答就略過（改由 test_submit_daily_answer 測送出）"""
    answer = recent_daily_questions[0].my_answer
    if answer is None:
        pytest.skip("今天的每日一問還沒回答，沒有可修改的回答")
    return answer


# ---------- 前置作業：通知權限 ----------

_NOTIFICATION_UNDECIDED_SCRIPT = """
(() => {
  // 同一個分頁只清一次「稍後再說」的暫停時間，之後 reload 仍保留測試中寫入的值
  if (!sessionStorage.getItem('__autotest_notif_reset')) {
    localStorage.removeItem('%s');
    sessionStorage.setItem('__autotest_notif_reset', '1');
  }
  // 模擬瀏覽器通知權限「尚未決定」；使用者按允許時一律回覆拒絕（不在伺服器註冊推播）
  if (typeof Notification !== 'undefined') {
    let permission = 'default';
    Object.defineProperty(Notification, 'permission', { get: () => permission, configurable: true });
    Notification.requestPermission = () => { permission = 'denied'; return Promise.resolve('denied'); };
  }
})();
""" % StorageKey.NOTIF_PROMPT_DISMISSED_UNTIL


@pytest.fixture
def notification_permission_undecided(driver):
    """背景執行時 Chromium 的通知權限是 denied、開視窗時是 default，網站只有 default 才跳通知視窗；
    這裡統一模擬成 default，讓通知視窗測試在兩種模式結果一致"""
    driver.add_init_script(_NOTIFICATION_UNDECIDED_SCRIPT)
    yield


@pytest.fixture(scope="session")
def post_api_service(rest_client):
    return PostApiService(rest_client)


# ---------- 前置作業：蜂蜜、許願瓶（只讀，取 API 資料當 UI 驗證的預期值） ----------

@pytest.fixture
def honey_status(honey_api_service, member_token):
    return honey_api_service.get_honey_status_and_verify(member_token)


@pytest.fixture
def honey_summary(honey_api_service, member_token):
    return honey_api_service.get_honey_summary_and_verify(member_token)


@pytest.fixture
def honey_transactions(honey_api_service, member_token):
    return honey_api_service.get_honey_transactions_and_verify(member_token)


@pytest.fixture
def my_leaderboard_entry(honey_api_service, member_token):
    return honey_api_service.get_my_leaderboard_entry_and_verify(member_token)


@pytest.fixture
def others_wishes(post_api_service, member_token):
    return post_api_service.get_others_wishes_and_verify(member_token)


# ---------- 前置作業：個人資料 ----------

@pytest.fixture
def my_profile(user_api_service, member_token):
    """用 API 取得目前的個人資料，當作 UI 驗證的預期值"""
    return user_api_service.get_my_profile_and_verify(member_token)


@pytest.fixture
def restore_my_profile(user_api_service, member_token):
    """先用 API 備份暱稱與整包 introductionData，測完用 API 寫回
    （UI 儲存會整包覆蓋 introductionData，沒帶到的欄位會被清掉，所以還原不能靠 UI）"""
    original = user_api_service.get_my_profile_and_verify(member_token)
    yield original
    user_api_service.restore_my_profile_and_verify(member_token, original)


# ---------- 前置作業：每日喜歡額度（免費男性會員每天 3 次） ----------

@pytest.fixture
def like_quota_available(honey_api_service, member_token):
    quota = honey_api_service.get_interaction_quota_and_verify(member_token)
    if not quota.is_unlimited and quota.remaining <= 0:
        pytest.skip(f"今日喜歡額度已用完（{quota.used}/{quota.daily_limit}），明天再跑")


@pytest.fixture
def like_quota_exhausted(honey_api_service, member_token):
    quota = honey_api_service.get_interaction_quota_and_verify(member_token)
    if quota.is_unlimited or quota.remaining > 0:
        pytest.skip(f"今日喜歡額度還有 {quota.remaining} 次，無法測額度用完的情境")

import allure
import pytest


@allure.feature("Sugarbee UI Test")
@allure.story("帳號設定")
@allure.title("切換字級大小")
@allure.description("在帳號設定點字級按鈕，確認按鈕變成選取狀態，且 localStorage 的 sugarbee-font-size 同步更新")
@allure.severity(allure.severity_level.MINOR)
def test_change_font_size(account_setting_service, account_setting_path, label, storage_value):
    account_setting_service.change_font_size_and_verify(account_setting_path, label, storage_value)


@allure.feature("Sugarbee UI Test")
@allure.story("帳號設定")
@allure.title("切換介面語言")
@allure.description("在帳號設定點語言按鈕，確認頁面文字切換成對應語言")
@allure.severity(allure.severity_level.NORMAL)
def test_change_language(account_setting_service, account_setting_path, label, expected_title):
    account_setting_service.change_language_and_verify(account_setting_path, label, expected_title)


@allure.feature("Sugarbee UI Test")
@allure.story("帳號設定")
@allure.title("切換電子郵件通知")
@allure.description("在帳號設定切換「電子郵件通知」，確認開關切換，且重新進入頁面後維持切換後的狀態；測完用 API 設回開啟。"
                    "已知問題：前端沒有從後端讀回這個設定，重新整理後一律顯示開啟")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.xfail(reason="已知問題：重新整理後電子郵件通知開關沒有讀回後端設定，一律顯示開啟", strict=True)
def test_toggle_email_notification(restore_email_notification, account_setting_service, account_setting_path,
                                   restore_allow):
    account_setting_service.toggle_email_notification_and_verify(account_setting_path)


@allure.feature("Sugarbee UI Test")
@allure.story("帳號設定")
@allure.title("字級重新整理後保留")
@allure.description("在帳號設定改字級後重新整理，確認按鈕仍為選取狀態、localStorage 保留")
@allure.severity(allure.severity_level.MINOR)
def test_change_font_size_keep_after_reload(account_setting_service, account_setting_path, label, storage_value):
    account_setting_service.change_font_size_and_keep_after_reload_and_verify(account_setting_path, label, storage_value)


@allure.feature("Sugarbee UI Test")
@allure.story("帳號設定")
@allure.title("語言重新整理後保留")
@allure.description("在帳號設定切換語言後重新整理，確認頁面仍是切換後的語言")
@allure.severity(allure.severity_level.MINOR)
def test_change_language_keep_after_reload(account_setting_service, account_setting_path, label, expected_title):
    account_setting_service.change_language_and_keep_after_reload_and_verify(account_setting_path, label, expected_title)

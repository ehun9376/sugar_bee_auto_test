import allure

from api.model.user_model import LoginRequest
from page_object.operator.common_operator import CommonOperator
from page_object.operator.login_operator import LoginOperator
from page_object.operator.register_operator import RegisterOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class LoginService:
    def __init__(self, driver: PlaywrightDriver):
        self.login = LoginOperator(driver)
        self.common = CommonOperator(driver)
        self.register = RegisterOperator(driver)

    @allure.step("UI 開啟登入頁 {login_path}")
    def open_login_page_and_verify(self, login_path: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        assert self.login.is_password_input_visible(), "密碼欄位沒有出現"
        assert self.login.is_submit_enabled(), "登入按鈕不可點"
        assert self.login.is_line_login_visible(), "LINE 登入按鈕沒有出現"
        assert self.login.is_google_login_visible(), "Google 登入按鈕沒有出現"

    @allure.step("UI 從登入頁點「立即註冊」前往 {register_path}")
    def go_to_register_from_login_and_verify(self, login_path: str, register_path: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.click_register_link()
        assert self.login.is_url_match(f"{register_path}(\\?|$)"), f"沒有導到 {register_path}"

    @allure.step("UI 以錯誤帳密登入 {email}，預期提示「{expected_message}」")
    def login_with_invalid_account_and_verify(self, login_path: str, email: str, password: str,
                                              expected_message: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.input_email(email)
        self.login.input_password(password)
        self.login.click_submit()
        assert self.common.is_alert_dialog_visible(), "登入失敗沒有出現提示對話框"
        message = self.common.get_alert_dialog_message()
        assert message == expected_message, f"提示訊息應為「{expected_message}」，實際為「{message}」"
        assert self.login.is_url_match(f"{login_path}(\\?|$)"), "登入失敗卻離開了登入頁"
        assert not self.common.get_user_token(), "登入失敗卻寫入了 userToken"

    @allure.step("UI 以 Email 登入，應進入 {member_home_path}")
    def login_with_email_and_verify(self, login_path: str, member_home_path: str, account: LoginRequest) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.input_email(account.email)
        self.login.input_password(account.password)
        self.login.click_submit()
        assert self.login.is_url_match(f"{member_home_path}(\\?|$)", timeout=20_000), "登入後沒有進入會員首頁"
        assert self.common.get_user_token(), "登入後 localStorage 沒有 userToken"

    @allure.step("UI 在登入頁點「{provider}」，應跳轉到第三方登入頁（不實際登入）")
    def login_with_third_party_redirect_and_verify(self, login_path: str, provider: str, expected_url: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        if provider == "LINE":
            self.login.click_line_login()
        elif provider == "Google":
            self.login.click_google_login()
        else:
            raise ValueError(f"未知的第三方登入 {provider}")
        assert self.login.is_url_match(expected_url, timeout=20_000), \
            f"沒有跳轉到 {provider} 登入頁，目前網址 {self.login.get_current_url()}"

    @allure.step("UI 從登入頁進入忘記密碼，以格式錯誤的信箱 {email} 送出，應提示「{expected_message}」")
    def request_password_reset_with_invalid_email_and_verify(self, login_path: str, forgot_path: str, email: str,
                                                             expected_message: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.click_forgot_password()
        assert self.login.is_url_match(f"{forgot_path}(\\?|$)"), \
            f"沒有進入忘記密碼頁，目前網址 {self.login.get_current_url()}"
        assert self.register.is_forgot_email_input_visible(), "忘記密碼頁沒有信箱欄位"
        self.register.input_forgot_email(email)
        self.register.click_forgot_send()
        assert self.common.is_alert_dialog_visible(), "沒有跳出提示對話框"
        message = self.common.get_alert_dialog_message()
        assert message == expected_message, f"提示應為「{expected_message}」，實際為「{message}」"

    @allure.step("UI 在登入頁只用 Tab 鍵移動，焦點應依序到 信箱 → 密碼 → 忘記密碼 → 登入")
    def navigate_login_form_by_keyboard_and_verify(self, login_path: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.focus_email()
        assert self.login.is_email_focused(), "點信箱欄位後焦點不在信箱"
        self.login.press_key("Tab")
        assert self.login.is_password_focused(), "從信箱按 Tab 應到密碼欄位"
        self.login.press_key("Tab")
        assert self.login.is_forgot_password_focused(), "從密碼按 Tab 應到「忘記密碼?」"
        self.login.press_key("Tab")
        assert self.login.is_submit_focused(), "再按 Tab 應到「登入」按鈕"

    @allure.step("UI 在密碼欄按 Enter 應送出登入（以錯誤帳密 {email}，應提示「{expected_message}」）")
    def submit_login_by_enter_and_verify(self, login_path: str, email: str, password: str,
                                         expected_message: str) -> None:
        self.login.open(login_path)
        self._verify_login_page_opened()
        self.login.input_email(email)
        self.login.input_password(password)
        self.login.press_key("Enter")
        assert self.common.is_alert_dialog_visible(), "在密碼欄按 Enter 沒有送出登入（沒有出現提示）"
        message = self.common.get_alert_dialog_message()
        assert message == expected_message, f"提示應為「{expected_message}」，實際為「{message}」"

    def _verify_login_page_opened(self) -> None:
        assert self.login.is_heading_visible(), "登入頁標題沒有出現"
        assert self.login.is_email_input_visible(), "電子信箱欄位沒有出現"

    @allure.step("UI 未登入開啟 {member_path} 被導到登入頁，登入後應回到 {member_path}")
    def login_after_deep_link_and_verify(self, member_path: str, login_path: str, account: LoginRequest) -> None:
        self.login.open(member_path)
        assert self.login.is_url_match(f"{login_path}(\\?|$)", timeout=20_000), "未登入開啟會員頁應被導到登入頁"
        self._verify_login_page_opened()
        self.login.input_email(account.email)
        self.login.input_password(account.password)
        self.login.click_submit()
        assert self.login.is_url_match(f"{member_path}(\\?|$)", timeout=20_000), \
            f"登入後應回到原本要去的 {member_path}，目前網址 {self.login.get_current_url()}"

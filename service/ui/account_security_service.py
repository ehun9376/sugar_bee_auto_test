import allure

from api.model.user_model import LoginRequest
from page_object.operator.account_security_operator import AccountSecurityOperator
from page_object.operator.common_operator import CommonOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class AccountSecurityService:
    """只測會被擋下的輸入：不會真的改密碼、不會寄驗證信"""

    def __init__(self, driver: PlaywrightDriver):
        self.security = AccountSecurityOperator(driver)
        self.common = CommonOperator(driver)

    @allure.step("UI 用無效的輸入變更密碼，應提示「{expected_message}」")
    def change_password_with_invalid_input_and_verify(self, password_path: str, old_password: str,
                                                      new_password: str, confirm_password: str,
                                                      expected_message: str) -> None:
        self.security.open(password_path)
        assert self.security.is_password_form_visible(), "變更密碼頁沒有密碼欄位"
        self.security.input_old_password(old_password)
        self.security.input_new_password(new_password)
        self.security.input_confirm_password(confirm_password)
        self.security.click_password_save()
        self._verify_alert(expected_message)
        assert self.security.is_url_match(f"{password_path}(\\?|$)"), "變更失敗不應離開變更密碼頁"

    @allure.step("UI 變更密碼（原密碼 → 臨時密碼），應提示「{expected_message}」並離開變更密碼頁")
    def change_password_and_verify(self, password_path: str, original: LoginRequest, temp: LoginRequest,
                                   expected_message: str) -> None:
        self.security.open(password_path)
        assert self.security.is_password_form_visible(), "變更密碼頁沒有密碼欄位"
        self.security.input_old_password(original.password)
        self.security.input_new_password(temp.password)
        self.security.input_confirm_password(temp.password)
        self.security.click_password_save()
        self._verify_alert(expected_message)
        assert self.security.is_url_match(r"/app/user(info)?\?|/app/userinfo$", timeout=20_000), \
            f"變更成功後應導到個人頁，目前網址 {self.security.get_current_url()}"

    @allure.step("UI 用格式錯誤的信箱 {email} 發送驗證碼，應提示「{expected_message}」")
    def send_email_code_with_invalid_email_and_verify(self, email_verify_path: str, email: str,
                                                      expected_message: str) -> None:
        self.security.open(email_verify_path)
        assert self.security.is_email_input_visible(), "信箱驗證頁沒有信箱欄位"
        self.security.input_email(email)
        self.security.click_send_code()
        self._verify_alert(expected_message)

    @allure.step("UI 用格式錯誤的手機號碼 {phone} 發送簡訊驗證碼，應提示「{expected_message}」")
    def send_phone_code_with_invalid_phone_and_verify(self, phone_verify_path: str, phone: str,
                                                      expected_message: str) -> None:
        self.security.open(phone_verify_path)
        assert self.security.is_phone_input_visible(), "手機驗證頁沒有手機號碼欄位"
        self.security.input_phone(phone)
        self.security.click_send_sms_code()
        self._verify_alert(expected_message)

    def _verify_alert(self, expected_message: str) -> None:
        assert self.common.is_alert_dialog_visible(), "沒有跳出提示對話框"
        message = self.common.get_alert_dialog_message()
        assert message == expected_message, f"提示應為「{expected_message}」，實際為「{message}」"

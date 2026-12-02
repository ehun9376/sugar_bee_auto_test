import allure

from page_object.operator.common_operator import CommonOperator
from page_object.operator.register_operator import RegisterOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class RegisterService:
    """註冊精靈只測前端驗證：不送出有效的信箱 / 手機號碼（會寄信 / 發簡訊），不建立帳號"""

    def __init__(self, driver: PlaywrightDriver):
        self.register = RegisterOperator(driver)
        self.common = CommonOperator(driver)

    @allure.step("UI 註冊精靈從第 1 步按「繼續」到第 2 步，再按返回回到第 1 步")
    def go_through_register_steps_and_verify(self, register_path: str) -> None:
        self._open_step2(register_path)
        self.register.click_back(2)
        assert self.register.is_step_visible(1), "按返回後沒有回到第 1 步"

    @allure.step("UI 註冊第 2 步以無效的{field_label}「{value}」發送驗證碼，應提示「{expected_message}」")
    def send_register_code_with_invalid_input_and_verify(self, register_path: str, field: str, field_label: str,
                                                         value: str, expected_message: str) -> None:
        self._open_step2(register_path)
        if field == "email":
            self.register.input_email(value)
            self.register.click_send_email_code()
        elif field == "phone":
            self.register.input_phone(value)
            self.register.click_send_sms_code()
        else:
            raise ValueError(f"未知的欄位 {field}")
        self._verify_alert(expected_message)
        assert self.register.is_step_visible(2), "驗證失敗應停留在第 2 步"

    @allure.step("UI 註冊第 2 步未填資料按「下一步」，應提示「{expected_message}」並停在第 2 步")
    def go_next_with_empty_form_and_verify(self, register_path: str, expected_message: str) -> None:
        self._open_step2(register_path)
        self.register.click_next()
        self._verify_alert(expected_message)
        assert self.register.is_step_visible(2), "資料未填應停留在第 2 步"

    def _open_step2(self, register_path: str) -> None:
        self.register.open(register_path)
        assert self.register.is_step_visible(1), "註冊頁沒有顯示第 1 步"
        self.register.click_continue()
        assert self.register.is_step_visible(2), "按「繼續」後沒有到第 2 步"

    def _verify_alert(self, expected_message: str) -> None:
        assert self.common.is_alert_dialog_visible(), "沒有跳出提示對話框"
        message = self.common.get_alert_dialog_message()
        assert message == expected_message, f"提示應為「{expected_message}」，實際為「{message}」"

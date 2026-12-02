from page_object.core_page.base_operator import BaseOperator
from page_object.locator.account_security_locator import AccountSecurityLocator as L


class AccountSecurityOperator(BaseOperator):
    def input_old_password(self, text: str) -> None:
        self.driver.fill(L.OLD_PASSWORD_INPUT, text, secret=True)

    def input_new_password(self, text: str) -> None:
        self.driver.fill(L.NEW_PASSWORD_INPUT, text, secret=True)

    def input_confirm_password(self, text: str) -> None:
        self.driver.fill(L.CONFIRM_PASSWORD_INPUT, text, secret=True)

    def click_password_save(self) -> None:
        self.driver.click(L.PASSWORD_SAVE_BUTTON)

    def input_email(self, email: str) -> None:
        self.driver.fill(L.EMAIL_INPUT, email)

    def click_send_code(self) -> None:
        self.driver.click(L.SEND_CODE_BUTTON)

    def is_password_form_visible(self) -> bool:
        return self.driver.is_visible(L.OLD_PASSWORD_INPUT, timeout=20_000)

    def is_email_input_visible(self) -> bool:
        return self.driver.is_visible(L.EMAIL_INPUT, timeout=20_000)

    def input_phone(self, phone: str) -> None:
        self.driver.fill(L.PHONE_INPUT, phone)

    def click_send_sms_code(self) -> None:
        self.driver.click(L.SEND_SMS_CODE_BUTTON)

    def is_phone_input_visible(self) -> bool:
        return self.driver.is_visible(L.PHONE_INPUT, timeout=20_000)

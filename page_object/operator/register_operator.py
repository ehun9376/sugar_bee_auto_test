from page_object.core_page.base_operator import BaseOperator
from page_object.locator.register_locator import RegisterLocator as L


class RegisterOperator(BaseOperator):
    def click_continue(self) -> None:
        self.driver.click(L.CONTINUE_BUTTON)

    def click_next(self) -> None:
        self.driver.click(L.NEXT_BUTTON)

    def click_back(self, step: int) -> None:
        self.driver.click(L.back_button(step))

    def input_email(self, email: str) -> None:
        self.driver.fill(L.EMAIL_INPUT, email)

    def click_send_email_code(self) -> None:
        self.driver.click(L.SEND_EMAIL_CODE_BUTTON)

    def input_phone(self, phone: str) -> None:
        self.driver.fill(L.PHONE_INPUT, phone)

    def click_send_sms_code(self) -> None:
        self.driver.click(L.SEND_SMS_CODE_BUTTON)

    def input_forgot_email(self, email: str) -> None:
        self.driver.fill(L.FORGOT_EMAIL_INPUT, email)

    def click_forgot_send(self) -> None:
        self.driver.click(L.FORGOT_SEND_BUTTON)

    def is_step_visible(self, step: int) -> bool:
        return self.driver.is_visible(L.step_is(step), timeout=20_000)

    def is_forgot_email_input_visible(self) -> bool:
        return self.driver.is_visible(L.FORGOT_EMAIL_INPUT, timeout=20_000)

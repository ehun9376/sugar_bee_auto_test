from page_object.core_page.base_operator import BaseOperator
from page_object.locator.login_locator import LoginLocator


class LoginOperator(BaseOperator):
    def input_email(self, email: str) -> None:
        self.driver.fill(LoginLocator.EMAIL_INPUT, email, secret=True)

    def input_password(self, password: str) -> None:
        self.driver.fill(LoginLocator.PASSWORD_INPUT, password, secret=True)

    def focus_email(self) -> None:
        self.driver.click(LoginLocator.EMAIL_INPUT)

    def press_key(self, key: str) -> None:
        self.driver.press_key(key)

    def is_email_focused(self) -> bool:
        return self.driver.is_focused(LoginLocator.EMAIL_INPUT)

    def is_password_focused(self) -> bool:
        return self.driver.is_focused(LoginLocator.PASSWORD_INPUT)

    def is_forgot_password_focused(self) -> bool:
        return self.driver.is_focused(LoginLocator.FORGOT_PASSWORD_BUTTON)

    def is_submit_focused(self) -> bool:
        return self.driver.is_focused(LoginLocator.SUBMIT_BUTTON)

    def click_submit(self) -> None:
        self.driver.click(LoginLocator.SUBMIT_BUTTON)

    def click_register_link(self) -> None:
        self.driver.click(LoginLocator.REGISTER_LINK)

    def is_heading_visible(self) -> bool:
        return self.driver.is_visible(LoginLocator.HEADING)

    def is_email_input_visible(self) -> bool:
        return self.driver.is_visible(LoginLocator.EMAIL_INPUT)

    def is_password_input_visible(self) -> bool:
        return self.driver.is_visible(LoginLocator.PASSWORD_INPUT)

    def is_submit_enabled(self) -> bool:
        return self.driver.is_enabled(LoginLocator.SUBMIT_BUTTON)

    def is_line_login_visible(self) -> bool:
        return self.driver.is_visible(LoginLocator.LINE_LOGIN_BUTTON)

    def is_google_login_visible(self) -> bool:
        return self.driver.is_visible(LoginLocator.GOOGLE_LOGIN_BUTTON)

    def click_line_login(self) -> None:
        self.driver.click(LoginLocator.LINE_LOGIN_BUTTON)

    def click_google_login(self) -> None:
        self.driver.click(LoginLocator.GOOGLE_LOGIN_BUTTON)

    def click_forgot_password(self) -> None:
        self.driver.click(LoginLocator.FORGOT_PASSWORD_BUTTON)

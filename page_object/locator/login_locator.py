"""/login 頁。網站目前沒有 data-testid，先用屬性 / 文字定位。"""
from page_object.core_page.core_locator import CoreLocator


class LoginLocator:
    HEADING = CoreLocator("登入頁標題", '//h1[normalize-space()="會員登入"]')
    EMAIL_INPUT = CoreLocator("電子信箱欄位", '//input[@placeholder="email@example.com"]')
    PASSWORD_INPUT = CoreLocator("密碼欄位", '//input[@type="password"]')
    # header 的「登入」按鈕包在 <a href="/login"> 裡，用 not(ancestor::a) 排除
    SUBMIT_BUTTON = CoreLocator("登入按鈕", '//button[normalize-space()="登入" and not(ancestor::a)]')
    FORGOT_PASSWORD_BUTTON = CoreLocator("忘記密碼按鈕", '//button[normalize-space()="忘記密碼?"]')
    REGISTER_LINK = CoreLocator("立即註冊連結", '//a[@href="/register" and normalize-space()="立即註冊"]')
    LINE_LOGIN_BUTTON = CoreLocator("LINE 登入按鈕", '//button[contains(normalize-space(),"以 LINE 登入")]')
    GOOGLE_LOGIN_BUTTON = CoreLocator("Google 登入按鈕", '//button[contains(normalize-space(),"以 Google 登入")]')

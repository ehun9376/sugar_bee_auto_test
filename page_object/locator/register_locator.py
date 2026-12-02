"""/register 註冊精靈與 /password 忘記密碼。
注意：只測前端驗證（格式錯誤、空白）。有效的信箱 / 手機號碼會真的寄驗證信 / 發簡訊，不可使用；
也不會走到建立帳號那一步。
"""
from page_object.core_page.core_locator import CoreLocator


class RegisterLocator:
    CONTINUE_BUTTON = CoreLocator("「繼續 >」按鈕", '//main//button[normalize-space()="繼續 >"]')
    NEXT_BUTTON = CoreLocator("「下一步」按鈕", '//main//button[normalize-space()="下一步"]')
    EMAIL_INPUT = CoreLocator("註冊信箱", '//main//input[@placeholder="請輸入電子信箱"]')
    SEND_EMAIL_CODE_BUTTON = CoreLocator("「發送信箱驗證碼」", '//main//button[normalize-space()="發送信箱驗證碼"]')
    PHONE_INPUT = CoreLocator("手機號碼", '//main//input[@placeholder="請輸入手機號碼"]')
    SEND_SMS_CODE_BUTTON = CoreLocator("「發送簡訊驗證碼」", '//main//button[normalize-space()="發送簡訊驗證碼"]')

    FORGOT_EMAIL_INPUT = CoreLocator("找回密碼信箱", '//main//input[@placeholder="請輸入註冊信箱"]')
    FORGOT_SEND_BUTTON = CoreLocator("找回密碼「發送」", '//main//button[normalize-space()="發送"]')

    @staticmethod
    def step_is(step: int, total: int = 6) -> CoreLocator:
        return CoreLocator(f"註冊第 {step}/{total} 步", f'//main//div[normalize-space()="註冊{step}/{total}"]')

    @staticmethod
    def back_button(step: int, total: int = 6) -> CoreLocator:
        # ⚠ 相對位置定位（步驟標示前的無文字按鈕），結構一改就會壞
        return CoreLocator("返回上一步", f'//main//div[normalize-space()="註冊{step}/{total}"]/preceding-sibling::button')

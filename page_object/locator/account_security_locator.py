"""/app/settingpassword 變更密碼、/app/emailverify 電子信箱驗證。
/app/phoneverify 手機驗證。
注意：除了 test_change_password_full_flow 會真的改密碼（測完改回），其餘只用來測「會被擋下」的輸入
（空白、不一致、太短、舊密碼錯、信箱 / 手機格式錯），不會寄驗證信或發簡訊。
"""
from page_object.core_page.core_locator import CoreLocator


class AccountSecurityLocator:
    # ⚠ 相對位置定位（三個密碼框沒有 name / placeholder，只能依順序），欄位順序一改就會壞
    OLD_PASSWORD_INPUT = CoreLocator("舊密碼", '(//main//input[@type="password"])[1]')
    NEW_PASSWORD_INPUT = CoreLocator("新密碼", '(//main//input[@type="password"])[2]')
    CONFIRM_PASSWORD_INPUT = CoreLocator("確認新密碼", '(//main//input[@type="password"])[3]')
    PASSWORD_SAVE_BUTTON = CoreLocator("變更密碼「儲存」", '//main//button[normalize-space()="儲存"]')

    PHONE_INPUT = CoreLocator("手機號碼欄位", '//main//input[@placeholder="請輸入手機號碼"]')
    SEND_SMS_CODE_BUTTON = CoreLocator("「發送簡訊驗證碼」按鈕", '//main//button[normalize-space()="發送簡訊驗證碼"]')

    EMAIL_INPUT = CoreLocator("電子信箱欄位", '//main//input[@placeholder="請輸入電子信箱"]')
    SEND_CODE_BUTTON = CoreLocator("「發送驗證碼」按鈕", '//main//button[normalize-space()="發送驗證碼"]')

"""/app/settingline LINE 綁定。只讀連結網址，不點擊（點了會進 LINE 授權）。"""
from page_object.core_page.core_locator import CoreLocator


class LineBindingLocator:
    BIND_LINK = CoreLocator("「連結 LINE 帳號」連結", '//main//a[normalize-space()="連結 LINE 帳號"]')

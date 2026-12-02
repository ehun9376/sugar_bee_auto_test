"""/app/block 封鎖名單。網站目前沒有 data-testid，先用文字定位。
注意：解除封鎖會影響其他帳號，刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class BlockLocator:
    TITLE = CoreLocator("封鎖管理標題", '//main//p[normalize-space()="封鎖管理"]')
    EMPTY_MESSAGE = CoreLocator("沒有封鎖的用戶提示", '//main//p[normalize-space()="沒有封鎖的用戶"]')

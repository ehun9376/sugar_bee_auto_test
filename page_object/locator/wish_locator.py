"""/app/wishes 許願瓶。網站目前沒有 data-testid，先用標籤定位。
注意：每則願望都有「去聊天」按鈕（會對他人發起聊天），刻意不定義，避免測試誤點。
"""
from page_object.core_page.core_locator import CoreLocator


class WishLocator:
    WISH_ARTICLE = CoreLocator("願望卡片", '//main//article', visible_only=True)
    # 願望卡片內只有內文是 <p>，名字、年齡等都是 <span>
    FIRST_WISH_CONTENT = CoreLocator("第一則願望內文", '(//main//article)[1]//p')

"""/app/referral 推薦好友。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：「複製專屬連結」會寫入剪貼簿，不在測試範圍，刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class ReferralLocator:
    # ⚠ 相對位置定位（「我的推薦碼」下一個區塊裡的推薦碼），結構一改就會壞
    REFERRAL_CODE = CoreLocator("我的推薦碼", '//main//p[normalize-space()="我的推薦碼"]/following-sibling::div[1]/p')
    SHARE_LINK = CoreLocator("專屬連結",
                             '//main//p[starts-with(normalize-space(),"http") and contains(normalize-space(),"?c=")]')

    @staticmethod
    def stat_value(label: str) -> CoreLocator:
        # ⚠ 相對位置定位（統計標籤前一個段落的數字），結構一改就會壞
        return CoreLocator(f"推薦戰績「{label}」", f'//main//p[normalize-space()="{label}"]/preceding-sibling::p[1]')

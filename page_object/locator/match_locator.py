"""/app/match 配對頁（含 /app/matches、/app/liked-me、/app/likes-sent 分頁）
網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：額度用完時跳出的選單有「蜂蜜補次數」「升級 VIP」等付費按鈕，刻意不定義，避免測試誤點。
"""
from page_object.core_page.core_locator import CoreLocator


class MatchLocator:
    SKIP_BUTTON = CoreLocator("略過按鈕", '//main//button[@aria-label="略過"]', visible_only=True)
    LIKE_BUTTON = CoreLocator("喜歡按鈕", '//main//button[@aria-label="喜歡"]', visible_only=True)

    # ⚠ 相對位置定位（從略過按鈕往上找卡片再找名字），卡片結構一改就會壞
    _TOP_CARD_NAME_XPATH = ('//main//button[@aria-label="略過"]'
                            '/ancestor::div[contains(@class,"cursor-grab")][1]//p[contains(@class,"text-2xl")]')
    TOP_CANDIDATE_NAME = CoreLocator("目前候選人名字", _TOP_CARD_NAME_XPATH, visible_only=True)

    QUOTA_EXHAUSTED_TITLE = CoreLocator(
        "配對次數用完提示", '//div[contains(@class,"overlay-scrim")]//*[normalize-space()="今日配對次數已用完"]',
        visible_only=True)
    QUOTA_EXHAUSTED_CONTINUE_BUTTON = CoreLocator(
        "繼續瀏覽按鈕", '//div[contains(@class,"overlay-scrim")]//button[normalize-space()="繼續瀏覽"]',
        visible_only=True)

    @staticmethod
    def tab(tab_name: str) -> CoreLocator:
        return CoreLocator(f"「{tab_name}」分頁", f'//main//a[@role="tab" and normalize-space()="{tab_name}"]')

    @staticmethod
    def top_candidate_name_not(name: str) -> CoreLocator:
        """目前候選人已經不是 name（用來等卡片換下一張）"""
        return CoreLocator(f"候選人名字不是「{name}」",
                           f'{MatchLocator._TOP_CARD_NAME_XPATH}[normalize-space()!="{name}"]', visible_only=True)

    MATCHES_EMPTY_MESSAGE = CoreLocator("還沒有配對提示", '//main//p[normalize-space()="還沒有配對，去探索更多人吧！"]')
    LIKED_ME_EMPTY_MESSAGE = CoreLocator("還沒有人喜歡你提示",
                                         '//main//p[normalize-space()="還沒有人喜歡你，繼續完善個人檔案吧！"]')

    @staticmethod
    def liked_user_age(name: str, age: int) -> CoreLocator:
        """「我喜歡的」名單中某人的年齡（只看不點，點了會進對方個人頁、留下瀏覽紀錄）"""
        return CoreLocator(f"我喜歡的「{name}」{age} 歲",
                           f'//main//button[.//p[normalize-space()="{name}"]]//*[normalize-space()="{age}"]')

    @staticmethod
    def liked_user(name: str) -> CoreLocator:
        """「我喜歡的」名單中的使用者"""
        return CoreLocator(f"我喜歡的名單「{name}」", f'//main//button[.//p[normalize-space()="{name}"]]')

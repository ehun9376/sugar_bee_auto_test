"""/app/daily-question 每日一問。網站目前沒有 data-testid，先用屬性 / 文字定位。
注意：回答一律設為「配對限定」，「公開」按鈕刻意不定義；
其他人回答旁的「😊」（回應）與「搭話」（發起聊天）會和他人互動，也刻意不定義。
"""
from page_object.core_page.core_locator import CoreLocator


class DailyQuestionLocator:
    ANSWER_INPUT = CoreLocator("回答輸入框", '//main//textarea[@placeholder="分享你的想法..."]')
    ANSWER_COUNTER = CoreLocator("回答字數", '//main//span[contains(normalize-space(),"/ 100")]')
    SUBMIT_ENABLED = CoreLocator("「送出回答」可點", '//main//button[normalize-space()="送出回答" and not(@disabled)]')
    SUBMIT_DISABLED = CoreLocator("「送出回答」不可點", '//main//button[normalize-space()="送出回答" and @disabled]')
    SUBMIT_BUTTON = CoreLocator("「送出回答」按鈕", '//main//button[normalize-space()="送出回答"]')
    MATCH_ONLY_BUTTON = CoreLocator("「配對限定」按鈕", '//main//button[normalize-space()="配對限定"]')
    EDIT_BUTTON = CoreLocator("「修改」按鈕", '//main//button[normalize-space()="修改"]')
    SAVE_EDIT_BUTTON = CoreLocator("「儲存修改」按鈕", '//main//button[normalize-space()="儲存修改"]')
    CANCEL_EDIT_BUTTON = CoreLocator("「取消」修改", '//main//button[normalize-space()="取消"]')
    ANSWERED_BADGE = CoreLocator("「已回答」標記", '//main//span[normalize-space()="已回答"]')

    @staticmethod
    def day_button(label: str) -> CoreLocator:
        return CoreLocator(f"日期「{label}」", f'//main//button[normalize-space()="{label}"]')

    @staticmethod
    def question_content(content: str) -> CoreLocator:
        return CoreLocator(f"題目「{content}」", f'//main//p[normalize-space()="{content}"]')

    @staticmethod
    def question_category(category: str) -> CoreLocator:
        return CoreLocator(f"題目分類「{category}」", f'//main//span[normalize-space()="{category}"]')

    @staticmethod
    def my_answer_is(text: str) -> CoreLocator:
        # ⚠ 相對位置定位（「我的回答」下一個段落），結構一改就會壞
        return CoreLocator(f"我的回答為「{text}」",
                           f'//main//p[normalize-space()="我的回答"]/following-sibling::p[1][normalize-space()="{text}"]')

    @staticmethod
    def visibility_note(text: str) -> CoreLocator:
        return CoreLocator(f"可見範圍「{text}」", f'//main//p[starts-with(normalize-space(),"{text}")]')

    @staticmethod
    def answer_counter_is(text: str) -> CoreLocator:
        return CoreLocator(f"回答字數為「{text}」", f'//main//span[normalize-space()="{text}"]')

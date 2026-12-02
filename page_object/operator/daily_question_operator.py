from page_object.core_page.base_operator import BaseOperator
from page_object.locator.daily_question_locator import DailyQuestionLocator


class DailyQuestionOperator(BaseOperator):
    """回答只能設為「配對限定」：沒有「公開」的點擊方法"""

    def click_day(self, label: str) -> None:
        self.driver.click(DailyQuestionLocator.day_button(label))

    def click_match_only(self) -> None:
        self.driver.click(DailyQuestionLocator.MATCH_ONLY_BUTTON)

    def click_submit(self) -> None:
        self.driver.click(DailyQuestionLocator.SUBMIT_BUTTON)

    def click_edit(self) -> None:
        self.driver.click(DailyQuestionLocator.EDIT_BUTTON)

    def click_save_edit(self) -> None:
        self.driver.click(DailyQuestionLocator.SAVE_EDIT_BUTTON)

    def is_answered_badge_visible(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.ANSWERED_BADGE, timeout=20_000)

    def is_edit_button_visible(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.EDIT_BUTTON, timeout=20_000)

    def is_my_answer_showing(self, text: str) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.my_answer_is(text), timeout=20_000)

    def is_visibility_note_visible(self, text: str) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.visibility_note(text))

    def input_answer(self, text: str) -> None:
        self.driver.fill(DailyQuestionLocator.ANSWER_INPUT, text)

    def is_question_visible(self, content: str) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.question_content(content), timeout=20_000)

    def is_category_visible(self, category: str) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.question_category(category))

    def is_answer_input_visible(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.ANSWER_INPUT, timeout=20_000)

    def is_answer_counter_showing(self, text: str) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.answer_counter_is(text))

    def is_submit_enabled(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.SUBMIT_ENABLED)

    def is_submit_disabled(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.SUBMIT_DISABLED)

    def type_answer(self, text: str) -> None:
        self.driver.type_text(DailyQuestionLocator.ANSWER_INPUT, text)

    def get_answer_value(self) -> str:
        return self.driver.get_input_value(DailyQuestionLocator.ANSWER_INPUT)

    def is_edit_button_present(self) -> bool:
        return self.driver.is_visible(DailyQuestionLocator.EDIT_BUTTON, timeout=3_000)

    def click_cancel_edit(self) -> None:
        self.driver.click(DailyQuestionLocator.CANCEL_EDIT_BUTTON)

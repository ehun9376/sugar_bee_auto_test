import allure

from api.model.daily_question_model import DailyQuestionItem, MyDailyAnswer
from page_object.operator.daily_question_operator import DailyQuestionOperator
from page_object.playwright_driver.playwright_driver import PlaywrightDriver


class DailyQuestionService:
    """每日一問回答一律設為「配對限定」（帳號沒有配對時沒有人看得到），不點「公開」"""

    def __init__(self, driver: PlaywrightDriver):
        self.dq = DailyQuestionOperator(driver)

    @allure.step("UI 開啟每日一問，今天的題目應與 API 一致")
    def open_daily_question_and_verify(self, daily_question_path: str, today: DailyQuestionItem) -> None:
        self.dq.open(daily_question_path)
        self._verify_question_shown(today)

    @allure.step("UI 在每日一問切換到「{label}」，題目應與 API 一致")
    def switch_daily_question_day_and_verify(self, daily_question_path: str, label: str,
                                             expected: DailyQuestionItem) -> None:
        self.dq.open(daily_question_path)
        self.dq.click_day(label)
        self._verify_question_shown(expected)

    @allure.step("UI 在每日一問輸入回答 {answer}（不送出），按鈕與字數應隨輸入更新")
    def type_daily_answer_without_submit_and_verify(self, daily_question_path: str, answer: str) -> None:
        self.dq.open(daily_question_path)
        assert self.dq.is_answer_input_visible(), "沒有回答輸入框（今天可能已回答過）"
        assert self.dq.is_submit_disabled(), "沒輸入時「送出回答」應不可點"
        self.dq.input_answer(answer)
        assert self.dq.is_answer_counter_showing(f"{len(answer)} / 100"), f"字數應顯示 {len(answer)} / 100"
        assert self.dq.is_submit_enabled(), "輸入後「送出回答」應可點"
        self.dq.input_answer("")
        assert self.dq.is_answer_counter_showing("0 / 100"), "清空後字數應顯示 0 / 100"
        assert self.dq.is_submit_disabled(), "清空後「送出回答」應不可點"

    @allure.step("UI 送出每日一問回答「{answer}」，可見範圍「{visibility_label}」")
    def submit_daily_answer_and_verify(self, daily_question_path: str, answer: str, visibility_label: str,
                                       visibility_note: str) -> None:
        self.dq.open(daily_question_path)
        assert self.dq.is_answer_input_visible(), "沒有回答輸入框（今天可能已回答過）"
        self.dq.input_answer(answer)
        self.dq.click_match_only()
        self.dq.click_submit()
        self._verify_my_answer(answer, visibility_note)

    @allure.step("UI 修改每日一問回答（從候選回答中換成和目前不同的一句），可見範圍「{visibility_label}」")
    def edit_daily_answer_and_verify(self, daily_question_path: str, current: MyDailyAnswer, candidates: list[str],
                                     visibility_label: str, visibility_note: str) -> str:
        """回傳修改後的回答"""
        new_answer = next((a for a in candidates if a != current.content), None)
        assert new_answer, "候選回答都和目前的回答相同，無法測修改"
        self.dq.open(daily_question_path)
        assert self.dq.is_edit_button_visible(), "沒有「修改」按鈕（今天可能還沒回答）"
        self.dq.click_edit()
        assert self.dq.is_answer_input_visible(), "點「修改」後沒有出現輸入框"
        self.dq.input_answer(new_answer)
        self.dq.click_match_only()
        self.dq.click_save_edit()
        self._verify_my_answer(new_answer, visibility_note)
        return new_answer

    def _verify_my_answer(self, answer: str, visibility_note: str) -> None:
        assert self.dq.is_answered_badge_visible(), "沒有顯示「已回答」"
        assert self.dq.is_my_answer_showing(answer), f"「我的回答」沒有顯示「{answer}」"
        assert self.dq.is_visibility_note_visible(visibility_note), f"沒有顯示「{visibility_note}」"

    def _verify_question_shown(self, item: DailyQuestionItem) -> None:
        q = item.question
        assert self.dq.is_question_visible(q.content), f"沒有顯示題目「{q.content}」"
        assert self.dq.is_category_visible(q.category), f"沒有顯示分類「{q.category}」"

    @allure.step("UI 在每日一問逐字輸入 {max_len} + {over_by} 個字，應停在 {max_len} 字（不送出）")
    def type_daily_answer_over_limit_and_verify(self, daily_question_path: str, max_len: int, over_by: int) -> int:
        """回傳輸入框最後的字數；已回答時進入修改模式，測完按「取消」不儲存"""
        self.dq.open(daily_question_path)
        editing = self.dq.is_edit_button_present()
        if editing:
            self.dq.click_edit()
        assert self.dq.is_answer_input_visible(), "沒有回答輸入框"
        self.dq.input_answer("")
        self.dq.type_answer("測" * (max_len + over_by))
        length = len(self.dq.get_answer_value())
        assert length == max_len, f"逐字輸入 {max_len + over_by} 字後應停在 {max_len} 字，實際 {length} 字"
        assert self.dq.is_answer_counter_showing(f"{max_len} / {max_len}"), f"字數應顯示 {max_len} / {max_len}"
        if editing:
            self.dq.click_cancel_edit()
        else:
            self.dq.input_answer("")
        return length

import allure

from api.model.daily_question_model import DailyQuestionItem
from api.model.user_model import AuthToken
from api.operation.daily_question_operation import DailyQuestionOperation
from core.rest_client import RestClient


class DailyQuestionApiService:
    def __init__(self, client: RestClient):
        self.daily_question = DailyQuestionOperation(client)

    @allure.step("API 取得近期每日一問（第 0 筆為今天）")
    def get_recent_daily_questions_and_verify(self, token: AuthToken) -> list[DailyQuestionItem]:
        status, body = self.daily_question.get_recent_daily_question(token)
        assert status == 200, f"API 取得每日一問失敗，status={status}"
        assert body and body.items, "API 沒有任何每日一問"
        return body.items

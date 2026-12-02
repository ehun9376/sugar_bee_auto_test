from api.model.daily_question_model import RecentDailyQuestionResponse
from api.model.user_model import AuthToken
from api.path.daily_question_path import DailyQuestionPath
from core.rest_client import RestClient


class DailyQuestionOperation:
    def __init__(self, client: RestClient):
        self.path = DailyQuestionPath(client)

    def get_recent_daily_question(self, token: AuthToken) -> tuple[int, RecentDailyQuestionResponse | None]:
        res = self.path.get_read_recent_daily_question(token.value, {"Accept": "application/json"})
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, RecentDailyQuestionResponse.model_validate(res.json())

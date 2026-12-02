from pydantic import BaseModel

from api.model import contract_model as m
from api.model.user_model import AuthToken
from api.path.coupon_path import CouponPath
from api.path.daily_question_path import DailyQuestionPath
from api.path.honey_path import HoneyPath
from api.path.match_path import MatchPath
from api.path.post_path import PostPath
from api.path.user_path import UserPath
from core.rest_client import RestClient

_HEADERS = {"Accept": "application/json"}


class ContractOperation:
    """呼叫會員 API 並轉成合約 model；欄位或型別不符時 model_validate 會拋出 ValidationError（由 Service 判斷）"""

    def __init__(self, client: RestClient):
        user, honey, match = UserPath(client), HoneyPath(client), MatchPath(client)
        coupon, daily, post = CouponPath(client), DailyQuestionPath(client), PostPath(client)
        self._contracts: dict[str, tuple] = {
            "/user/me": (user.get_read_user_me, m.MeContract),
            "/honey/me": (honey.get_read_honey_me, m.HoneyMeContract),
            "/honey/transactions": (lambda t, h: honey.get_read_honey_transactions(t, h, {"page": 1, "pageSize": 100}),
                                    m.HoneyTransactionsContract),
            "/honey/summary": (honey.get_read_honey_summary, m.HoneySummaryContract),
            "/honey/leaderboard": (honey.get_read_honey_leaderboard, m.LeaderboardContract),
            "/honey/interaction-quota": (honey.get_read_interaction_quota, m.InteractionQuotaContract),
            "/honey/wheel": (honey.get_read_honey_wheel, m.WheelContract),
            "/honey/packs": (honey.get_read_honey_packs, m.HoneyPacksContract),
            "/match/candidates": (match.get_read_match_candidates, m.CandidatesContract),
            "/match/likes-sent": (match.get_read_likes_sent, m.LikesSentContract),
            "/post/otherswish": (post.get_read_others_wish, m.OthersWishContract),
            "/daily-question/recent": (daily.get_read_recent_daily_question, m.RecentDailyQuestionContract),
            "/coupon/my": (coupon.get_read_my_coupon, m.MyCouponContract),
        }

    def get_contract(self, endpoint: str, token: AuthToken) -> tuple[int, BaseModel | None]:
        if endpoint not in self._contracts:
            raise ValueError(f"沒有登記合約的 API：{endpoint}")
        path_method, model = self._contracts[endpoint]
        res = path_method(token.value, _HEADERS)
        if res.status_code != 200:
            return res.status_code, None
        return res.status_code, model.model_validate(res.json())

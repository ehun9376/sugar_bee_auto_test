from api.path.coupon_path import CouponPath
from api.path.daily_question_path import DailyQuestionPath
from api.path.honey_path import HoneyPath
from api.path.match_path import MatchPath
from api.path.post_path import PostPath
from api.path.purchase_path import PurchasePath
from api.path.user_path import UserPath
from core.rest_client import RestClient

_HEADERS = {"Accept": "application/json"}


class AuthCheckOperation:
    """用指定的 token（None = 不帶）呼叫會員 API，只回傳 status code（回應不是正常資料，無法轉 model）"""

    def __init__(self, client: RestClient):
        user, honey, match = UserPath(client), HoneyPath(client), MatchPath(client)
        coupon, purchase = CouponPath(client), PurchasePath(client)
        daily, post = DailyQuestionPath(client), PostPath(client)
        self._endpoints = {
            "/user/me": user.get_read_user_me,
            "/user/myBlacklist": user.get_read_my_blacklist,
            "/user/othersViewHistory": user.get_read_others_view_history,
            "/user/referral/me": user.get_read_my_referral,
            "/user/firebase-token": user.get_read_firebase_token,
            "/honey/me": honey.get_read_honey_me,
            "/honey/transactions": lambda t, h: honey.get_read_honey_transactions(t, h, {"page": 1, "pageSize": 1}),
            "/honey/summary": honey.get_read_honey_summary,
            "/honey/leaderboard": honey.get_read_honey_leaderboard,
            "/honey/interaction-quota": honey.get_read_interaction_quota,
            "/honey/wheel": honey.get_read_honey_wheel,
            "/honey/packs": honey.get_read_honey_packs,
            "/match": match.get_read_matches,
            "/match/liked-me": match.get_read_liked_me,
            "/match/likes-sent": match.get_read_likes_sent,
            "/match/candidates": match.get_read_match_candidates,
            "/coupon/my": coupon.get_read_my_coupon,
            "/purchase/myPurchaseRecord": purchase.get_read_my_purchase_record,
            "/daily-question/recent": daily.get_read_recent_daily_question,
            "/post/otherswish": post.get_read_others_wish,
        }

    def get_status(self, endpoint: str, token: str | None) -> int:
        if endpoint not in self._endpoints:
            raise ValueError(f"沒有登記的 API：{endpoint}")
        return self._endpoints[endpoint](token, _HEADERS).status_code

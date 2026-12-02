import allure

from api.operation.auth_check_operation import AuthCheckOperation
from core.rest_client import RestClient


class AuthCheckApiService:
    def __init__(self, client: RestClient):
        self.auth = AuthCheckOperation(client)

    @allure.step("API 不帶 token 與帶假 token 呼叫 {endpoint}，都應被拒絕")
    def access_member_api_without_valid_token_and_verify(self, endpoint: str, fake_token: str,
                                                         no_token_status: list[int], fake_token_status: list[int]) -> dict:
        """回傳 {"no_token": status, "fake_token": status}"""
        no_token = self.auth.get_status(endpoint, None)
        fake = self.auth.get_status(endpoint, fake_token)
        assert no_token in no_token_status, f"{endpoint} 不帶 token 應回 {no_token_status}，實際 {no_token}"
        assert fake in fake_token_status, f"{endpoint} 帶假 token 應回 {fake_token_status}，實際 {fake}"
        return {"no_token": no_token, "fake_token": fake}

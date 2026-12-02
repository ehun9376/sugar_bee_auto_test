"""/post/* API"""
import requests

from api.path.auth_header import with_auth
from core.rest_client import RestClient


class PostPath:
    def __init__(self, client: RestClient):
        self.client = client

    def get_read_others_wish(self, token: str | None, headers: dict) -> requests.Response:
        return self.client.get("/post/otherswish", headers=with_auth(headers, token))

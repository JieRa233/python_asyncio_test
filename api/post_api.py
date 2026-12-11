import httpx

from core.http_client import HttpClient


class PostApi:
    def __init__(self,client: HttpClient):
        self._client = client

    async def get_post(self, post_id: int) -> httpx.Response:
        return await self._client.get(f"/posts/{post_id}")

    async def create_post(self, payload: dict) -> httpx.Response:
        return await self._client.post("/posts", json=payload)

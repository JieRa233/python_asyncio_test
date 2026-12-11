from utils.load_yaml import load_url_yaml

ENDPOINTS = load_url_yaml()["endpoints"]


class TestGetComments:

    async def test_get_post_comments(self, post_api):
        """GET /posts/1/comments：查询指定帖子的评论列表，校验状态码为 200"""
        response = await post_api.get_post(ENDPOINTS["post_comments"])

        assert response.status_code == 200

import pytest
import logging
from utils.load_yaml import load_url_yaml

# 接口路径在模块级读取，避免每条用例重复解析 YAML
ENDPOINTS = load_url_yaml()["endpoints"]

logger = logging.getLogger(__name__)

class TestGetPost:
    # 已在pytest.ini中配置了用例auto作为异步用例，此处配置是为了标记这是一个异步用例
    @pytest.mark.asyncio
    # 注入conftest里的http_client
    async def test_get_post_detail(self, create_temp_post, post_api):
        """GET /posts/1：查询单篇帖子，校验状态码为 200"""
        # http_client 是 session 级 fixture，连接由连接池复用，用例里不要关闭它
        logger.info(f"初始化结果{create_temp_post}")
        response = await post_api.get_post(ENDPOINTS["post_detail"])

        assert response.status_code == 200

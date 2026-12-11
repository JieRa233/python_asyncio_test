import pytest_asyncio
import logging

logger = logging.getLogger(__name__)


@pytest_asyncio.fixture
async def create_temp_post(post_api):
    """
    对此目录下的用例进行测试前、后处理
    """
    payload = {"name": 11, "age": 11, "msg": 11}
    response = await post_api.create_post(payload)
    # 将响应结果发给注入了此函数的测试用例
    yield response
    # 执行清理
    logger.info("清理")
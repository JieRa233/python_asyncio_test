import pytest
import pytest_asyncio

from api.post_api import PostApi
from core.http_client import HttpClient
from utils.load_yaml import load_url_yaml


@pytest.fixture(scope="session")
def config() -> dict:
    """接口配置：整个测试会话只读一次（load_url_yaml 内部已缓存）"""
    return load_url_yaml()


@pytest.fixture(scope="session")
def auth_token() -> str:
    """会话级鉴权 token：真实项目里替换为登录接口的返回值"""
    return "test-token///"


@pytest_asyncio.fixture(scope="session", loop_scope="session")
#如果 fixture 函数里包含 await 表达式，就一定要用 pytest_asyncio.fixture
async def http_client(config, auth_token):
    """会话级异步客户端：整个测试会话共用一个连接池，结束后统一关闭

    loop_scope="session" 必须与 pytest.ini 里的 asyncio_default_test_loop_scope 一致，
    否则 fixture 创建的客户端会和用例跑在不同的事件循环上。
    """
    async with HttpClient(
        base_url=config["base_url"],
        token=auth_token,
        timeout=config["timeout"],
    ) as client:
        # 这里返回的是一个协程对象，使用它时必须加上await
        yield client
        print("yield后")

@pytest_asyncio.fixture(scope="session", loop_scope="session")
async def post_api(http_client):
    return PostApi(http_client)

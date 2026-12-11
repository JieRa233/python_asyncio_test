import logging

import httpx

# 按模块命名，日志里能直接看出是哪个文件输出的
logger = logging.getLogger(__name__)


class HttpClient:
    def __init__(self,base_url: str , token: str | None = None , timeout: float = 10.0):
        headers = {"Authorization": token} if token else {}
        # 使用异步客户端
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
            #httpx 连接限制设置
            limits=httpx.Limits(max_connections=50, max_keepalive_connections=20),
        )

    # 定义协程函数
    async def request(self, method: str , url: str , **kwargs ) -> httpx.Response:
        # 请求前记录一行，便于排查哪个接口出的问题
        logger.info("请求 %s %s", method, url)
        # 通过await启动
        response = await self._client.request(method, url, **kwargs)
        # 响应后记录状态码
        logger.info("响应 %s %s -> %s", method, url, response.status_code)
        return response

    async def get(self, url: str , **kwargs ) -> httpx.Response:
        return await self.request( "GET" , url, **kwargs)

    async def post(self, url: str , **kwargs ) -> httpx.Response:
        return await self.request( "POST" , url, **kwargs)

    async def aclose(self) -> None:
        await self._client.aclose()

    """
    异步上下文管理的入口
    当当代码执行到 async with ... as ...: 这一行时，会自动调用此方法
    """
    async def __aenter__(self) -> "HttpClient":
        # 返回当前类的实例
        return self

    """
    异步上下文管理的出口
    当 async with 代码块执行完毕（无论是正常执行完毕，还是中途抛出了异常），都会自动调用此方法。
    *exc接收异常信息（异常类型、异常值、回溯信息）
    """
    async def __aexit__(self, *exc) -> None:
        await self.aclose()
# 项目结构说明

基于 pytest + httpx 的异步接口自动化测试框架，按"配置 - 客户端 - 业务接口 - 用例"分层。

## 目录结构

```text
Project_Root/
├── api/                        # 业务接口层：一个资源一个类，一个接口一个方法
│   └── post_api.py             # 帖子相关接口（查询、创建），内部调用 HttpClient
├── config/                     # 配置与测试数据，均为 YAML
│   ├── config.yaml             # 环境配置：base_url、timeout、endpoints 路径
│   └── data.yaml               # 测试数据：参数化用例的数据源
├── core/                       # 核心封装
│   └── http_client.py          # 基于 httpx.AsyncClient 的异步请求封装（唯一出网口）
├── utils/                      # 工具类
│   └── load_yaml.py            # YAML 读取（绝对路径 + 缓存）
├── testcases/                  # 测试用例，按业务模块分子目录
│   └── test1/
│       ├── conftest.py         # 该目录专属的前置/后置 fixture
│       ├── test_one.py         # 查询单篇帖子
│       ├── test_two.py         # 查询帖子评论
│       └── test_three.py       # 创建帖子（参数化）
├── logs/                       # 日志输出（运行时自动创建，无需提交）
│   └── pytest.log
├── conftest.py                 # 全局 fixture：config、auth_token、http_client、post_api
├── pytest.ini                  # pytest 主配置：用例目录、异步模式、日志
├── run_tests.py                # 主执行入口
└── 结构.md                     # 本文件
```

## 分层职责

| 层级 | 位置 | 职责 | 约束 |
| --- | --- | --- | --- |
| 配置层 | `config/` | 维护地址、超时、接口路径、测试数据 | 用例中不出现硬编码 URL |
| 核心层 | `core/` | 封装请求细节（连接池、超时、请求头、日志） | 换 HTTP 库只改这一层 |
| 业务层 | `api/` | 一个接口一个方法，屏蔽 method/URL/参数格式 | 不写断言，不透传 httpx 参数 |
| 用例层 | `testcases/` | 组织数据、调用业务层、断言 | 只验证业务结果 |
| 支撑层 | `utils/` | 通用工具（YAML 读取等） | 无业务语义 |

## 关键配置

- `pytest.ini`
  - `testpaths = testcases`：递归收集所有用例
  - `asyncio_mode = auto`：`async def` 用例自动识别，无需逐个加 `@pytest.mark.asyncio`
  - `asyncio_default_fixture_loop_scope` / `asyncio_default_test_loop_scope` = `session`：fixture 与用例共用同一个事件循环，保证 session 级连接池可用
- 日志：`log_cli` 输出到控制台，同时写入 `logs/pytest.log`；排查连接问题可临时把 `log_file_level` 调为 `DEBUG`

## Fixture 层级

- 根 `conftest.py`（session 级，全项目可用）
  - `config`：接口配置
  - `auth_token`：鉴权 token
  - `http_client`：异步客户端，全局共享一个连接池，会话结束统一关闭
  - `post_api`：业务接口实例，依赖 `http_client`
- `testcases/test1/conftest.py`（仅对该目录生效）
  - 目录专属的前置/后置逻辑，与根 fixture 叠加而非替换
  - 需要 `await` 的逻辑必须用 `pytest_asyncio.fixture`；纯同步操作用普通 `@pytest.fixture`
  - 同名 fixture 就近覆盖根目录的定义

## 执行方式

```bash
# 全量执行
python -m pytest

# 指定目录
python -m pytest testcases/test1

# 或用入口脚本
python run_tests.py
```

## 待补充

- `reports/`：测试报告输出目录，接入 `pytest-html` 或 Allure 后使用
- `run_tests.py`：目前仅调用 `pytest.main`，后续可扩展为解析 `--env`、`-n` 等参数

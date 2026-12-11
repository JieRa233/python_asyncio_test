from functools import lru_cache
from pathlib import Path

import yaml

# 项目根目录：用绝对路径拼配置文件，保证从任意工作目录启动 pytest 都能读到
BASE_DIR = Path(__file__).resolve().parent.parent

"""
@lru_cache使用了缓存淘汰算法，优化于@cache缓存装饰器
存储该函数第一次调用的结果，后续调用该函数使用同一参数会优先使用缓存
maxsize设置最大缓存容量，达到此容量后淘汰最少使用到的缓存
"""
@lru_cache(maxsize=None)
def _load_yaml(file_path: str) -> dict:
    """读取 YAML 并缓存：同一文件在整个进程内只解析一次"""
    with open(BASE_DIR / file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_url_yaml() -> dict:
    """接口配置：base_url、timeout、endpoints"""
    return _load_yaml("config/config.yaml")


def load_data_yaml() -> dict:
    """测试数据：参数化用例的数据源"""
    return _load_yaml("config/data.yaml")

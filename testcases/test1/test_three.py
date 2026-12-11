import pytest

from utils.load_yaml import load_data_yaml, load_url_yaml

# 参数化数据：每条为 [name, age, msg, 期望状态码]
POST_DATA = load_data_yaml()["post_data_1"]
# ENDPOINTS = load_url_yaml()["endpoints"]


class TestCreatePost:

    @pytest.mark.parametrize("name,age,msg,expected", POST_DATA)
    async def test_create_post(self, post_api, name, age, msg, expected):
        """POST /posts：创建帖子，校验返回状态码与数据一致"""
        payload = {"name": name, "age": age, "msg": msg}

        # payload 直接作为位置参数传入，json= 序列化由 PostApi 内部完成
        response = await post_api.create_post(payload)

        assert response.status_code == expected

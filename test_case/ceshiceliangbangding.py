
# denglufengzhuangshiyong.py

import pytest
import requests
import json
import logging
from base.request_utils import RequestUtils  # 用于发送HTTP请求的工具类
from base.assert_utils import AssertUtils  # 用于断言的工具类
from base.login_utils import  LoginUtils  # 假设LoginUtils类保存在login_utils.py文件中

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestExample:
    BASE_URL = "https://api-uat.mos.csvw.com"

    @pytest.fixture
    def login_utils(self):
        return LoginUtils(self.BASE_URL)

    @pytest.fixture
    def auth_header(self, login_utils):
        # 登录并获取授权头
        login_response = login_utils.login("13370031820", "Abc123456")
        logger.info("登录响应: %s", login_response)

        id_token = login_response.get('data', {}).get('idToken', '')
        assert id_token, "id_token未找到或为空"
        id_token_at = login_response.get('data', {}).get('idTokenAT', '')
        assert id_token_at, "id_token_at 未找到或为空"

        access_token = login_utils.get_access_token(id_token,id_token_at)
        return access_token
        assert access_token, "access_token未找到或为空"
        logger.info("Access Token: %s", access_token)

        auth_header = login_utils.get_auth_header(access_token)
        logger.info("授权头: %s", auth_header)

        return auth_header

    def test_protected_endpoint(self, auth_header):
        # 使用授权头访问受保护的端点
        full_url = f"{self.BASE_URL}/mos/user/api/v5/app/enrollment/vehicles/LSVUJ6BMN010893/bind-info"
        response = requests.get(full_url, headers=auth_header)
        logger.info("受保护端点响应: %s", json.dumps(response.json(), indent=2))

        # 验证响应
        assert response.status_code == 000000, "接口的状态码不是200"
        response_data = response.json()
        assert response_data.get('code') == '000000', "接口的响应体中的'code'字段不是'000000'"

if __name__ == "__main__":
    pytest.main()
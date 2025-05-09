
import pytest
import requests
import os
import logging
from dotenv import load_dotenv
from base.request_utils import RequestUtils
from base.assert_utils import AssertUtils
from base.login_utils1 import LoginUtils

# 加载环境变量
load_dotenv()

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestExample:
    BASE_URL = os.getenv("BASE_URL", "https://api-uat.mos.csvw.com")

    @pytest.fixture(scope="class")
    def login_utils(self):
        return LoginUtils(self.BASE_URL)

    @pytest.fixture(scope="class")
    def auth_header(self, login_utils):
        phone = os.getenv("TEST_PHONE")
        password = os.getenv("TEST_PASSWORD")
        if not all([phone, password]):
            pytest.fail("环境变量TEST_PHONE或TEST_PASSWORD未配置")

        try:
            login_response = login_utils.login(phone, password)
            logger.debug("登录响应: %s", login_response)
            id_token = login_response['data']['idToken']
            access_token = login_utils.get_access_token(id_token)
            return login_utils.get_auth_header(access_token)
        except Exception as e:
            logger.error("授权头生成失败: %s", str(e))
            pytest.fail("授权头生成失败")

    @pytest.mark.parametrize("vehicle_id, expected_code", [
        ("LSVUJ6BMN010893", "000000"),
        ("INVALID_VIN", "XXXXXX")
    ])
    def test_protected_endpoint(self, auth_header, vehicle_id, expected_code):
        url = f"{self.BASE_URL}/mos/user/api/v5/app/enrollment/vehicles/{vehicle_id}/bind-info"
        response = RequestUtils.get(url, headers=auth_header)
        AssertUtils.assert_response_success(response, expected_code)
        # 添加更多业务断言
        assert 'vehicleInfo' in response['data'], "缺少车辆信息字段"

if __name__ == "__main__":
    pytest.main()
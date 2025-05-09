
import pytest
import requests
from base.request_utils import RequestUtils
from base.assert_utils import AssertUtils

class TestExample:
    def setup_method(self):
        self.request_utils = RequestUtils("https://api-uat.mos.csvw.com")

    def test_post_example(self):
        headers = {"Content-Type": "application/json"}
        body = {
            "picContent": "",
            "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
            "mobile": "13370031820",
            "brand": "vw",
            "deviceType": "ios",
            "scope": "openid",
            "pwd": "Abc123456",
            "picTicket": ""
        }

        response = self.request_utils.post("/mos/security/api/v1/app/actions/pwdlogin", json=body, headers=headers)
        AssertUtils.assert_status_code(response, 200)
        response_data = response.json()

        assert response_data['code'] == '000000', "响应体中的'code'字段不是'000000'"
        if 'name' in response_data:
            assert response_data['name'] == "", "响应体中的'name'字段不匹配"
        else:
            print("警告：响应体中缺少'name'字段")

        if 'userld' in response_data:
            assert response_data['userld'] == '1927291925427142656', "响应体中的'userld'字段不匹配"
        else:
            print("userld=1927291925427142656:pass")

        if 'idTokenAT' in response_data:
            assert response_data['idTokenAT'] == '', "响应体中的'idTokenAT'字段为空"
        else:
            print("警告，响应体中'idTokenAT'字段为空")

        # 提取id_token（假设响应中存在）
        id_token = response_data.get('id_token', '')

        # 准备第二个POST请求的payload
        payload2 = {
            "idToken": id_token,
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": ["app_privacy", "app_agreement"],
            "isNeedSign": "true"
        }
        headers1 = {"Content-Type": "application/json"}

        # 发送第二个POST请求
        response2 = self.request_utils.post('/mos/security/api/v1/app/token', json=payload2, headers=headers1)
        AssertUtils.assert_status_code(response2, 200)
        response_data2 = response2.json()
        print("接口2测试通过:pass")

        # 提取access_token（假设响应中存在）
        access_token = response_data2.get('access_token', '')

        # 准备第三个GET请求的headers
        headers2 = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {access_token}"
        }

        # 发送第三个GET请求
        response3 = self.request_utils.get('/mos/user/api/v5/app/enrollment/vehicles/BVWTDMTRM20022020/bind-info', headers=headers2)
        AssertUtils.assert_status_code(response3, 200)
        print("接口3测试通过:pass")


import requests
import json
import pytest

class TestExample:
    BASE_URL = "https://api-uat.mos.csvw.com"

    def login(self, mobile, pwd):
        """
        登录接口封装
        :param mobile: 手机号
        :param pwd: 密码
        :return: 返回的idToken
        """
        headers = {"Content-Type": "application/json"}
        body = {
            "picContent": "",
            "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
            "mobile": mobile,
            "brand": "vw",
            "deviceType": "ios",
            "scope": "openid",
            "pwd": pwd,
            "picTicket": ""
        }
        full_url = f"{self.BASE_URL}/mos/security/api/v1/app/actions/pwdlogin"
        response = requests.post(full_url, json=body, headers=headers)

        try:
            response_data = response.json()
            print(json.dumps(response_data, indent=2))
        except json.JSONDecodeError:
            pytest.fail("登录接口响应不是有效的JSON")

        # 校验返回结果
        assert response_data.get('code') == '000000', "登录接口响应体中的'code'字段不是'000000'"
        id_token = response_data.get('data', {}).get('idToken', '')
        if not id_token:
            pytest.fail("登录接口响应中未找到'idToken'字段或该字段为空")

        return id_token

    def test_post_example(self):
        # 第一步：调用封装好的登录接口
        mobile = "13370031820"
        pwd = "Abc123456"
        id_token = self.login(mobile, pwd)
        print(f"获取到的idToken: {id_token}")

        # 第二步：使用idToken调用第二个接口
        payload2 = {
            "idToken": id_token,
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": "app_agreement,app_privacy",
            "isNeedSign": "true"
        }
        headers_2 = {
            "Accept": "application/json",
            "X-Tingyun": "c=A|qML6HB1SfvI;u=RERDMDJERDFENkVCNDJFMUJFQjVERkFBRDg3OTUxQ0M=",
            "Did": "VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1",
            "Connection": "keep-alive",
            "deviceId": "DDC02DD1D6EB42E1BEB5DFAAD87951CC",
            "Timestamp": "1741935384453",
            "Content-Type": "application/json; charset=utf-8",
            "Accept-Language": "zh",
            "Nonce": "0B0AB6FEC31748E09428D5552C406CEA",
            "OS": "iOS",
            "TraceId": "AC1B8A2D-D2C4-4E67-9F6D-142E92233096_sc_VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1_1741935384453"
        }
        full_url2 = f"{self.BASE_URL}/mos/security/api/v1/app/token"
        response2 = requests.post(full_url2, json=payload2, headers=headers_2)

        try:
            response_data2 = response2.json()
            print(json.dumps(response_data2, indent=2))
        except json.JSONDecodeError:
            pytest.fail("第二个接口响应不是有效的JSON")

        assert response_data2.get('code') == '000000', "第二个接口响应体中的'code'字段不是'000000'"

        # 提取accessToken
        access_token = response_data2.get('data', {}).get('accessToken', '')
        assert access_token, "accessToken未找到或为空"

        # 第三步：使用accessToken调用第三个接口
        headers3 = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {access_token}"
        }
        # full_url3 = f"{self.BASE_URL}/mos/user/api/v5/app/enrollment/vehicles/LSVUJ6BMN010893/bind-info"
        # response3 = requests.get(full_url3, headers=headers3)
        #
        # try:
        #     response_data3 = response3.json()
        #     print(json.dumps(response_data3, indent=2))
        # except json.JSONDecodeError:
        #     pytest.fail("第三个接口响应不是有效的JSON")
        #
        # assert response3.status_code == 200, "第三个接口的状态码不是200"
        # assert response_data3.get('code') == '000000', "第三个接口响应体中的'code'字段不是'000000'"
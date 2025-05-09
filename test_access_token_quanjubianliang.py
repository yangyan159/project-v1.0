



# import pytest
# import requests
# from base.request_utils import RequestUtils
# from base.assert_utils import AssertUtils
#
# class TestExample:
#     def test_post_example(self, setup_global_auth_tokens):
#         # 使用全局的 access_token 和 userID
#         global global_auth_tokens
#         print(f"在测试中使用全局 auth_tokens: {global_auth_tokens}")
#
#         # 你可以在这里添加其他测试逻辑，使用 global_auth_tokens['access_token'] 和 global_auth_tokens['user_id']
#
#     def test_another_request(self):
#         # 使用全局的 access_token 和 userID
#         global global_auth_tokens
#         if global_auth_tokens:
#             print(f"使用全局 access_token: {global_auth_tokens['access_token']}")
#             print(f"使用全局 user_id: {global_auth_tokens['user_id']}")
#             # 这里可以发送新的请求，携带 access_token
#         else:
#             pytest.fail("access_token 或 user_id 未获取到，请先运行 test_post_example")


import pytest
import requests
import json
# import jwt
from base.request_utils import RequestUtils
from base.assert_utils import AssertUtils
from base.request_utils import RequestUtils




class TestExample:
    def test_post_example(self, access_token, user_id):
        # 使用全局变量
        print(f"测试中使用全局变量: access_token={access_token}, user_id={user_id}")
        # 实例化 RequestUtils
        request_utils = RequestUtils()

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
        # 发送第一个POST请求
        base_url = "https://api-uat.mos.csvw.com"
        endpoint = "/mos/security/api/v1/app/actions/pwdlogin"
        response = request_utils.post(endpoint, json=body, headers=headers)
        # response = RequestUtils.post("/mos/security/api/v1/app/actions/pwdlogin", json=body, headers=headers)
        AssertUtils.assert_status_code(response, 200)
        response_data = response.json()
        print("接口1测试通过:pass")

        # 断言响应体中的'code'字段为'000000'
        assert response_data['code'] == '000000', "响应体中的'code'字段不是'000000'"
        # if 'name' in response_data:
        #     assert response_data['name'] == "", "响应体中的'name'字段不匹配"
        # else:
        #     # 可选：记录一个警告或执行其他逻辑
        #     print("警告：响应体中缺少'name'字段")
        #     # 检查'userld'字段（如果存在）
        #     if 'userld' in response_data:
        #         assert response_data['userld'] == '1927291925427142656', "响应体中的'userld'字段不匹配"
        #     else:
        #         # 可选：记录一个警告或执行其他逻辑
        #         print("userld=1927291925427142656:pass")
        #         if 'idTokenAT' in response_data:
        #             assert response_data['idTokenAT'] == ''   "响应体中的'idTokenAT'字段为空"
        #         else:
        #             print("警告，响应体中'idTokenAT'字段为空")

        # 从第一个响应中提取id_token
        id_token = response_data.get('id_token', '')

        # # 从第一个响应中提取id_token
        # def get_id_token(url, payload):
        #     response = requests.post(url, data=payload)
        #     if response.status_code == 200:
        #         try:
        #             response_data = response.json()
        #             id_token = response_data['id_token']
        #             return id_token
        #         except KeyError:
        #             return "响应数据中未找到 id_token"
        #         except ValueError:
        #             return "响应数据不是有效的 JSON 格式"
        #     else:
        #         return f"请求失败，状态码: {response.status_code}"

        # 准备第二个POST请求的payload
        payload2 = {
            "idToken": "id_token",  # 注意这里应该是变量id_token，而不是字符串"id_token"
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": ["app_privacy,app_agreement"],  # 注意这里应该是一个列表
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

        # 发送第二个POST请求
        base_url = "https://api-uat.mos.csvw.com"
        endpoint_2 = "/mos/security/api/v1/app/token"
        response2 = request_utils.post(endpoint_2, json=payload2, headers=headers_2)
        # response2 = RequestUtils.post('/mos/security/api/v1/app/token', json=payload2,headers=headers1)
        AssertUtils.assert_status_code(response2, 200)
        response_data2 = response2.json()
        print("接口2测试通过:pass")
        AssertUtils.assert_status_code(response2, 200)

        # 从响应中提取id_token
        def get_access_token(url, payload):
            response = requests.post(url, data=payload)
            if response.status_code == 200:
                try:
                    response_data = response.json()
                    access_token = response_data['access_token']
                    return access_token
                except KeyError:
                    return "响应数据中未找到 access_token"
                except ValueError:
                    return "响应数据不是有效的 JSON 格式"
            else:
                return f"请求失败，状态码: {response.status_code}"

            def test_another_example(self, access_token, user_id):
                # 在另一个测试中使用全局变量
                print(f"在另一个测试中使用全局变量: access_token={access_token}, user_id={user_id}")

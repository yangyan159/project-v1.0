#
# import pytest
# import requests
# import json
# from urllib.parse import urlparse
# from base.request_utils import RequestUtils
# from base.assert_utils import AssertUtils
#
# class TestExample:
#     BASE_URL = "https://api-uat.mos.csvw.com"
#     def test_post_example(self):
#         headers = {"Content-Type": "application/json"}
#         # Define the base URL once
#         # 第一个POST请求
#         body = {
#             "picContent": "",
#     "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
#     "mobile": "13370031820",
#     "brand": "vw",
#     "deviceType": "ios",
#     "scope": "openid",
#     "pwd": "Abc123456",
#     "picTicket": ""
#         }
#
#         # headers = {"Content-Type": "application/json"}
#
#         # 发送第一个POST请求
#
#         BASE_URL = "https://api-uat.mos.csvw.com"
#         full_url = f"{self.BASE_URL}/mos/security/api/v1/app/actions/pwdlogin"
#         response = requests.post(full_url, json=body, headers=headers)
#         print(json.dumps(full_url))
#         print("第一个接口通过：pass")
#
#         AssertUtils.assert_status_code(response, 200)
#         try:
#            response_data = response.json()
#            print(response.json())
#         except json.JSONDecodeError:
#           pytest.fail("Response is not a valid JSON")
#         assert response_data['code']== '000000', "响应体中的'code'字段不是'000000'"
#         # 从响应中提取id_token
#         id_token = response_data.get('data', {}).get('idToken', '')
#         # 检查 idToken 是否存在
#         if not id_token:
#             print("警告：响应体中确少'id_token'字段或该字段为空")
#             # Optionally,you can fail the test explicitly if the token is required
#             pytest.fail("id_token 未找到或为空")
#         assert id_token, "id_token未找到或为空"
#         print(json.dumps(response_data, indent=2))
#
#
#         # 准备第二个POST请求的payload
#         payload2 = {
#             "idToken": "id_token", # 使用提取的 id_token
#             "idTokenAT": "",
#             "scope": "user",
#             "consentTypeList": "app_agreement,app_privacy",
#             "isNeedSign": "true"
#         }
#
#         headers_2 = {
#         "Accept": "application/json",
# 	"X-Tingyun": "c=A|qML6HB1SfvI;u=RERDMDJERDFENkVCNDJFMUJFQjVERkFBRDg3OTUxQ0M=",
# 	"Did": "VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1",
# 	"Connection": "keep-alive",
# 	"deviceId": "DDC02DD1D6EB42E1BEB5DFAAD87951CC",
# 	"Timestamp": "1741935384453",
# 	"Content-Type": "application/json; charset=utf-8",
# 	"Accept-Language": "zh",
# 	"Nonce": "0B0AB6FEC31748E09428D5552C406CEA",
# 	"OS": "iOS",
# 	"TraceId": "AC1B8A2D-D2C4-4E67-9F6D-142E92233096_sc_VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1_1741935384453"
#         }
#
#
#
#         # # 使用示例
#         # url = ensure_full_url('full_url2')
#         # request.prepare_url(url, params)
#         # 确保这里使用变量 full_url2
#         # 发送第二个POST请求
#         # BASE_URL = "https://api-uat.mos.csvw.com"
#         full_url2 = f"{self.BASE_URL}/mos/security/api/v1/app/token"
#         print(full_url2)
#         # def ensure_full_url(url):
#         #     # 检查 URL 是否已有模式
#         #     parsed = urlparse(url)
#         #     if not parsed.scheme:
#         #         # 如果没有模式，默认添加 https://
#         #         return f"https://{url}"
#         #     return url
#         response2 = requests.post(full_url2, json=payload2, headers=headers_2)
#
#         # AssertUtils.assert_status_code(response2, 200)
#         try:
#             response_data2 = response2.json()
#         except json.JSONDecodeError:
#             pytest.fail("Response 2 is not a valid JSON")
#         print(response2.json())
#         print("接口2测试通过:pass")
#         # 检查第二个请求的响应
#         # assert response2.status_code == 200, f"Expected status code 200, but got {response2.status_code}"
#
#         assert response_data2.get('code') == '000000', "响应体中的'code'字段不是'000000'"
#         print(json.dumps(response_data2, indent=2))
#         # print(response2.json())
#         #
#         # 从响应中提取access_token
#         access_token = response_data2.get('access_token', '')
#         assert access_token, "access_token未找到或为空"
#
#         # 准备第三个GET请求的headers
#         headers2 = {
#             "Content-Type": "application/json",
#             "Authorization": f"Bearer {access_token}"
#         }
#
#         # 发送第三个GET请求
#         BASE_URL = "https://api-uat.mos.csvw.com"
#         full_url3 = f"{BASE_URL}/mos/user/api/v5/app/enrollment/vehicles/BVWTDMTRM20022020/bind-info"
#         response3 = RequestUtils.get(full_url3, headers=headers2)
#         AssertUtils.assert_status_code(response3, 200)
#         print("接口3测试通过:pass")
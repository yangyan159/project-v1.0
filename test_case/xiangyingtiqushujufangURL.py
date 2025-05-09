


import requests
import json
import pytest


class TestExample:
    BASE_URL = "https://api-uat.mos.csvw.com"

    def test_post_example(self):
        headers = {"Content-Type": "application/json"}

        # 第一个POST请求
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

        full_url = f"{self.BASE_URL}/mos/security/api/v1/app/actions/pwdlogin"
        response = requests.post(full_url, json=body, headers=headers)
        print(json.dumps(full_url))
        print("第一个接口通过：pass")

        # AssertUtils.assert_status_code(response, 200)

        try:
            response_data = response.json()
            print(json.dumps(response_data, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response is not a valid JSON")

        assert response_data.get('code') == '000000', "响应体中的'code'字段不是'000000'"

        id_token = response_data.get('data', {}).get('idToken', '')
        if not id_token:
            print("警告：响应体中确少'id_token'字段或该字段为空")
            pytest.fail("id_token 未找到或为空")

        assert id_token, "id_token未找到或为空"
        print(json.dumps(response_data, indent=2))

        # 第二个POST请求
        payload2 = {
            "idToken": id_token,  # 使用提取的 id_token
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
        print(full_url2)

        response2 = requests.post(full_url2, json=payload2, headers=headers_2)
        # AssertUtils.assert_status_code(response2, 200)

        try:
            response_data2 = response2.json()
            print(json.dumps(response_data2, indent=2))  # 打印完整响应数据
        except json.JSONDecodeError:
            pytest.fail("Response 2 is not a valid JSON")

        print(response2.json())
        print("接口2测试通过:pass")

        # assert response2.status_code == 200, f"Expected status code 200, but got {response2.status_code}"
        assert response_data2.get('code') == '000000', "响应体中的'code'字段不是'000000'"

        print(json.dumps(response_data2, indent=2))
        # print(response2.json())
        #
        # 从响应中提取accessToken
        access_token = response_data2.get('data', {}).get('accessToken', '')
        assert access_token, "access_token未找到或为空"
        print(json.dumps(response_data2, indent=1))

        userId= response_data2.get('data', {}).get('userId', '')
        userId, "access_token未找到或为空"
        print(json.dumps(response_data2, indent=1))

        headers3 = {
            "Content-Type": "application/json",
            "X-Tingyun": "c=A|qML6HB1SfvI;u=RERDMDJERDFENkVCNDJFMUJFQjVERkFBRDg3OTUxQ0M=",
            "Did": "VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1",
            "Connection": "keep-alive",
            "deviceId": "DDC02DD1D6EB42E1BEB5DFAAD87951CC",
            "Timestamp": "1741935384453",
            "Accept-Language": "zh",
            "Nonce": "0B0AB6FEC31748E09428D5552C406CEA",
            "OS": "iOS",
            "TraceId": "AC1B8A2D-D2C4-4E67-9F6D-142E92233096_sc_VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1_1741935384453",
        #     "Authorization": "eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjU5M2RhNjRhLTMxNWUtNDJhZC04NmRhLTJkMDExNDcwMmQzZSIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQyNDk3OTcxLCJpYXQiOjE3NDI0NTQ3NzEsInJ0LWlkIjoiMjNhODFlN2QtOTc0Zi00YWQ4LWFiN2QtMGJiZjFmY2NmOGQ3IiwibGNzIjpbXSwianRpIjoiMjBmMjFjMjgtNDQ3My00NWExLWI4Y2EtZTE0YTFiNTg0OTA0In0.lhfMww7mQNUUCuoHLLJrBiAZHLXE53vA1z65WhLw12odXlFnKE15YiOhZCEmJ9R_YJgvBP88eG5GpEr_ajuBmg"
        #     "Authorization":   "Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjIyZTg5Nzg2LTQ4ZjItNGY1Mi04ZTQ4LWQ0Y2I4ZjIwMGIzZCIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQyNDk4MzUzLCJpYXQiOjE3NDI0NTUxNTMsInJ0LWlkIjoiOWIyMTNiMjktM2VjOC00Y2Y0LTk4NTYtYjBjMTJkMGM1ZTFhIiwibGNzIjpbXSwianRpIjoiNzIyMzEwOGItMDQ1NS00OWNkLWI4NjAtNjlhMzRhNTQ0ZDk2In0.mQEF3T0t7myrCoppM_ZAZYzjmQ-GdL9K1dgFFzOcmNN3KTv5eWZyOiinaiZV7TGkdPW4pKQoXioIroCdQ-CB_A"

        }
        # 合并headers2和headers3
        combined_headers = {**headers3, "Authorization": f"Bearer {access_token}"}
        # 验证 accessToken 是否有效
        validate_url = f"{self.BASE_URL}/mos/security/api/v1/app/token/validate"
        validate_response = requests.get(validate_url, headers={"Authorization": f"Bearer {access_token}"})
        if validate_response.status_code != 200:
            print("Token 无效或已过期")


        # 发送第三个GET请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url3 = f"{self.BASE_URL}/mos/security/api/v1/auth/psga/oprationList"

        response3 = requests.get(full_url3, headers=combined_headers)
        try:
            response_data3 = response3.json()
            print(json.dumps(response_data3, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 3 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url3)
        print(response3)
        print("接口3测试通过:pass")
        assert response3.status_code == 200, "第三个接口的状态码不是200"
        assert response_data3.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"

        # 发送获取SXToken请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url4 = f"{self.BASE_URL}/mos/operation/home/api/v2/users/{userId}/getSxToken"
        response4 = requests.get(full_url4, headers=combined_headers)
        try:
            response_data4 = response4.json()
            print(json.dumps(response_data4, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 4 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url4)
        print(response4)
        print("接口4测试通过:pass")
        assert response4.status_code == 200, "第三个接口的状态码不是200"
        assert response_data4.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"

        # 发送获取车辆列表请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url5 = f"{self.BASE_URL}/mos/user/api/v5/app/enrollment/users/{userId}/binding-vehicles"
        response5 = requests.get(full_url5, headers=combined_headers)
        try:
            response_data5 = response5.json()
            print(json.dumps(response_data5, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 5 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url5)
        print(response5)
        print("接口5测试通过:pass")
        assert response5.status_code == 200, "第三个接口的状态码不是200"
        assert response_data5.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"





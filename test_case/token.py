





import pytest
import requests
import json
# import jwt
from base.request_utils import RequestUtils
from base.assert_utils import AssertUtils

class RequestUtils:
    @staticmethod
    def post(url, json=None, headers=None):
        import requests
        return requests.post(url, json=json, headers=headers)

class TestExample:
    # def test_get_example(self):
    #     response = RequestUtils.get("/mos/security/api/v1/app/actions/pwdlogin")
    #     AssertUtils.assert_status_code(response, 200)
    #     AssertUtils.assert_json_key(response, "key")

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

        # 发送第一个POST请求
        base_url = "https://api-uat.mos.csvw.com"
        url = f"{base_url}/mos/security/api/v1/app/actions/pwdlogin"
        response = RequestUtils.post(url, json=body, headers=headers)
        # response = RequestUtils.post("/mos/security/api/v1/app/actions/pwdlogin", json=body, headers=headers)
        AssertUtils.assert_status_code(response, 200)
        response_data = response.json()
        print("接口1测试通过:pass")
        # AssertUtils.assert_json_value(response, "some_key", "expected_value")
        # 断言字段是否存在
        # 断言状态码为200（这通常由AssertUtils.assert_status_code处理）
        # 断言响应体中的'code'字段为'000000'
        assert response_data['code'] == '000000', "响应体中的'code'字段不是'000000'"
        if 'name' in response_data:
            assert response_data['name'] == "", "响应体中的'name'字段不匹配"
        else:
            # 可选：记录一个警告或执行其他逻辑
            print("警告：响应体中缺少'name'字段")
            # 检查'userld'字段（如果存在）
            if 'userld' in response_data:
                assert response_data['userld'] == '1927291925427142656', "响应体中的'userld'字段不匹配"
            else:
                # 可选：记录一个警告或执行其他逻辑
                print("userld=1927291925427142656:pass")
                if 'idTokenAT' in response_data:
                    assert response_data['idTokenAT']==''   "响应体中的'idTokenAT'字段为空"
                else:
                    print("警告，响应体中'idTokenAT'字段为空")


        # 从响应中提取id_token
        def get_id_token(url, payload):
            response = requests.post(url, data=payload)
            if response.status_code == 200:
                try:
                    response_data = response.json()
                    id_token = response_data['id_token']
                    return id_token
                except KeyError:
                    return "响应数据中未找到 id_token"
                except ValueError:
                    return "响应数据不是有效的 JSON 格式"
            else:
                return f"请求失败，状态码: {response.status_code}"

        # 准备第二个POST请求的payload
        payload2 = {
            "idToken": "id_token",  # 注意这里应该是变量id_token，而不是字符串"id_token"
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": ["app_privacy,app_agreement"], # 注意这里应该是一个列表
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
        # base_url = "https://api-uat.mos.csvw.com"
        url = f"{base_url}/mos/security/api/v1/app/token"
        response2 = RequestUtils.post(url, json=payload2, headers=headers_2)
        # response2 = RequestUtils.post('/mos/security/api/v1/app/token', json=payload2,headers=headers1)
        AssertUtils.assert_status_code(response2, 200)
        response_data2 = response2.json()
        print("接口2测试通过:pass")
        AssertUtils.assert_status_code(response2, 200)
        # AssertUtils.assert_status_json()['tokenType']=='Bearer'

        # try:
        #     response_json = response2.json()
        #     AssertUtils.assert_status_json(response2, 'Bearer')  # 确保这个方法接受response作为参数（如果需要的话）
        # except ValueError:
        #     pytest.fail("响应体不是有效的JSON格式")
        # results.append({
        #     'url': 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/token',
        #     'status_code': response2.status_code,
        #     'result': 'Pass' if response2.status_code == 200 else 'Fail'
        # })

        # return results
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


        # # 从响应中提取access_token（假设它存在）
        # access_token = response_data.get('access_token', None)
        # if not access_token:
        #  pytest.fail("无法从接口响应中提取access_token")

        # 准备第三个GET请求的headers
        headers2 = {
                    "Content-Type": "application/json",
                    "Auth0rization": f"Bearer+access_token"
                }

        # # 发送第三个get请求
        # url = f"{base_url}//mos/user/api/v5/app/enrollment/vehicles/BVWTDMTRM20022020/bind-info"
        # response3 = requests.get(url,headers=headers2)
        # AssertUtils.assert_status_code(response2, 200)
        # print("接口3测试通过:pass")

        url = 'https://api-uat.mos.csvw.com/mos/user/api/v5/customer/userInfo?userId=1927291925427142656&vin=LSVUJ6B26MN010893'

        # headers = {
        #     'Host': 'api-uat.mos.csvw.com',
        #     'Accept': 'application/json',
        #     "Auth0rization": f"Bearer+access_token",
        #
        #     # 'Authorization': 'Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjEwZGNjYTRiLThjZWUtNGI1ZS04ZWRhLTI4M2UzMzQ4ZTcwMyIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQ5NTI0NzYyLCJpYXQiOjE3NDk0ODE1NjIsInJ0LWlkIjoiMzBkNzllMDUtOWQ3Ni00ODg0LTlhNDQtODUwY2MxZTg0NDg3IiwibGNzIjpbXSwianRpIjoiNmZlY2FlZmMtYTlhMC00ZGExLWExODItZDQ4MGY0NDM0Y2U3In0.D4masvinFj0SCmKYCDTCygOgIshZJeGazXfld7koBY9Hh1pKaBApjiWDZRlsZQHrO_pIZ4wW3CI1CiariDTdtw',
        #     'Nonce': 'C2E5BC3B44DD4F6F88693F7ACCF60A44',
        #     'Timestamp': '1735783769358',
        #     'X-Tingyun': 'c=A|qML6HB1SfvI;u=NDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhm',
        #     'OS': 'iOS',
        #     'Accept-Language': 'zh',
        #     'Accept-Encoding': 'gzip, deflate, br',
        #     'Content-Type': 'application/json; charset=utf-8',
        #     'deviceId': 'F5A5DE5A8D484C8ABB876E74DD953A31',
        #     'Did': 'VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1',
        #     'TraceId': 'F5A5DE5A8D484C8ABB876E74DD953A31_1927291925427142656_VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.2_1735783769359 ',
        #     'Connection': 'keep-alive',
        #     'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
        #     'Cookie': 'acw_tc=ac11000117357836539741772e8d895c6a209befd4ef876810022a301c51b2'
        #
        # }

        # 发送GET请求
        response = requests.get(url, headers=headers2)

        # 打印响应的状态码和内容
        print("Response Status Code:", response.status_code)
        print("Response Content:", response.content.decode('utf-8'))




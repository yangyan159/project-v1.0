
import pytest
import requests

@pytest.fixture(scope="session")
def access_token():
    # 这里可以是获取access_token的逻辑
    # 例如，通过API请求或其他方式
    # 返回一个示例值，您需要替换为实际的获取逻辑
    return "your_access_token_here"

@pytest.fixture(scope="session")
def user_id():
    # 这里可以是获取user_id的逻辑
    # 例如，通过API请求或其他方式
    # 返回一个示例值，您需要替换为实际的获取逻辑
    return "your_user_id_here"

@pytest.fixture(scope="session", autouse=True)
def setup_global_auth_tokens(access_token, user_id):
    global global_auth_tokens, global_user_id
    global_auth_tokens = access_token
    global_user_id = user_id
    print(f"全局 auth_tokens 已设置: {global_auth_tokens}")
    print(f"全局 user_id 已设置: {global_user_id}")
    yield
    # 如果有清理工作，可以在这里进行
    print("清理工作...")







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


        # 从第一个响应中提取id_token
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


# 定义一个全局变量来存储 access_token
global_auth_tokens = None


@pytest.fixture(scope="session", autouse=True)
def setup_global_auth_tokens(access_token):
    global global_auth_tokens
    global_auth_tokens = access_token
    print(f"全局 auth_tokens 已设置: {global_auth_tokens}")
    yield
    # 如果有清理工作，可以在这里进行
    print("清理工作...")

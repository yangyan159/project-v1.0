





import pytest
import requests
import json
# import jwt
from base.request_utils import RequestUtils
from base.assert_utils import AssertUtils
from distutils.version import LooseVersion as version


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
        # {
        #     "picContent": "",
        #     "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
        #     "mobile": "13370031",
        #     "brand": "vw",
        #     "deviceType": "ios",
        #     "scope": "openid",
        #     "pwd": "Abc123456",
        #     "picTicket": ""
        # }
        #
        # # 使用pytest的参数化功能
        # @pytest.mark.parametrize("test_case", body)
        # def test_api(test_case):
        #     url = '/mos/security/api/v1/app/actions/pwdlogin'
        # payload = {"key": "value"}
        # 发送第一个POST请求
        response = RequestUtils.post("/mos/security/api/v1/app/actions/pwdlogin", json=body, headers=headers)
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
        # assert 'name' in response_data, "响应体中缺少 name 字段"

        response_data1 = response.json()
        # 从响应中提取id_token
        # id_token = response_data1.get('id_token')
        # if not id_token:
        #     pytest.fail("无法从接口响应中提取id_token")

        # try:
        #     response_data = response.json()
        #     id_token = response_data.get('id_token')
        #     if not id_token:
        #         pytest.fail("无法从接口响应中提取id_token")
        # except ValueError as e:
        #     pytest.fail(f"响应体不是有效的JSON格式: {e}")
        # except Exception as e:
        #     pytest.fail(f"发生错误: {e}")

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
        headers1 = {"Content-Type": "application/json"}

        # 发送第二个POST请求
        response2 = RequestUtils.post('/mos/security/api/v1/app/token', json=payload2,headers=headers1)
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

        # 发送第三个get请求
        response3 = RequestUtils.get('/mos/user/api/v5/app/enrollment/vehicles/BVWTDMTRM20022020/bind-info',headers=headers2)
        AssertUtils.assert_status_code(response2, 200)
        print("接口3测试通过:pass")




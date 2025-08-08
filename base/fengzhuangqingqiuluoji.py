import requests
import re
from typing import Optional, Dict, Any


class MOSLoginAPI:
    def __init__(self):
        # API端点
        self.api_url_1 = 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin'
        self.api_url_2 = 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/token'

        # 默认请求头
        self.headers_1 = {
            'Content-Type': 'application/json'
        }

        # 第二个请求的复杂请求头（可以根据需要动态更新）
        self.headers_2 = {
            'Host': 'api-uat.mos.csvw.com',
            'Accept': 'application/json',
            'Content-Type': 'application/json; charset=utf-8',
            'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
            'OS': 'ios',
            'Accept-Language': 'zh',
            'Accept-Encoding': 'gzip, deflate, br'
        }

        # 第二个API的请求体模板
        self.api_body_2_template = {
            "idToken": "",
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": "app_privacy,app_agreement",
            "isNeedSign": "true"
        }

    def _extract_id_token_from_response(self, response_text: str) -> Optional[str]:
        """从响应文本中提取idToken（备用方法）"""
        pattern = r'"idToken":"([^"]*)"'
        match = re.search(pattern, response_text)
        return match.group(1) if match else None

    def _get_id_token_from_json(self, response_json: Dict[str, Any]) -> Optional[str]:
        """从JSON响应中获取idToken"""
        try:
            return response_json.get('data', {}).get('idToken')
        except AttributeError:
            return None

    def password_login(self, mobile: str, password: str, device_id: str) -> Optional[Dict[str, Any]]:
        """
        第一步：密码登录获取idToken

        :param mobile: 手机号
        :param password: 密码
        :param device_id: 设备ID
        :return: 登录响应JSON或None（如果失败）
        """
        api_body_1 = {
            "picContent": "",
            "deviceId": device_id,
            "mobile": mobile,
            "brand": "vw",
            "deviceType": "ios",
            "scope": "openid",
            "pwd": password,
            "picTicket": ""
        }

        try:
            response = requests.post(
                self.api_url_1,
                json=api_body_1,
                headers=self.headers_1
            )
            response.raise_for_status()  # 如果响应状态码不是200，抛出异常

            response_json = response.json()
            id_token = self._get_id_token_from_json(response_json)

            if not id_token:
                # 尝试从原始文本中提取（备用方案）
                id_token = self._extract_id_token_from_response(response.text)
                if not id_token:
                    raise ValueError("Failed to extract idToken from response")

            return response_json

        except requests.exceptions.RequestException as e:
            print(f"Password login failed: {str(e)}")
            return None
        except ValueError as e:
            print(f"Password login error: {str(e)}")
            return None

    def get_token(self, id_token: str, device_id: str) -> Optional[Dict[str, Any]]:
        """
        第二步：使用idToken获取最终token

        :param id_token: 第一步获取的idToken
        :param device_id: 设备ID（需要与第一步相同）
        :return: token响应JSON或None（如果失败）
        """
        # 更新请求头中的设备相关字段
        headers = self.headers_2.copy()
        headers['deviceId'] = device_id
        headers['Did'] = device_id

        # 构造请求体
        api_body_2 = self.api_body_2_template.copy()
        api_body_2['idToken'] = id_token

        try:
            response = requests.post(
                self.api_url_2,
                json=api_body_2,
                headers=headers
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"Token retrieval failed: {str(e)}")
            return None

    def full_login(self, mobile: str, password: str, device_id: str) -> Optional[Dict[str, Any]]:
        """
        完整登录流程：密码登录 + 获取token

        :param mobile: 手机号
        :param password: 密码
        :param device_id: 设备ID
        :return: 最终token响应JSON或None（如果失败）
        """
        # 第一步：密码登录
        login_response = self.password_login(mobile, password, device_id)
        if not login_response:
            return None

        # 提取idToken
        id_token = self._get_id_token_from_json(login_response)
        if not id_token:
            print("No idToken found in password login response")
            return None

        # 第二步：获取最终token
        token_response = self.get_token(id_token, device_id)
        return token_response


# 使用示例
if __name__ == "__main__":
    # 初始化API客户端
    mos_api = MOSLoginAPI()

    # 执行完整登录流程
    login_result = mos_api.full_login(
        mobile="13370031820",
        password="Abc123456",
        device_id="VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1"
    )

    if login_result:
        print("Login successful!")
        print("Final token response:", login_result)
    else:
        print("Login failed")
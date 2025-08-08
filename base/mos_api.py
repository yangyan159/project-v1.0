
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

        self.headers_2 = {
            'Host': 'api-uat.mos.csvw.com',
            'Accept': 'application/json',
            'Content-Type': 'application/json; charset=utf-8',
            'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
            'OS': 'ios',
            'Accept-Language': 'zh',
            'Accept-Encoding': 'gzip, deflate, br',
            'deviceId': '',
            'Did': ''
        }

        self.api_body_2_template = {
            "idToken": "",
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": "app_privacy,app_agreement",
            "isNeedSign": "true"
        }

        self.access_token = None
        self.token_data = None
        self.device_id = None
        self.mobile = None

    def _extract_id_token_from_response(self, response_text: str) -> Optional[str]:
        pattern = r'"idToken":"([^"]*)"'
        match = re.search(pattern, response_text)
        return match.group(1) if match else None

    def _get_id_token_from_json(self, response_json: Dict[str, Any]) -> Optional[str]:
        try:
            return response_json.get('data', {}).get('idToken')
        except AttributeError:
            return None

    def password_login(self, mobile: str, password: str, device_id: str) -> Optional[Dict[str, Any]]:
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
                headers=self.headers_1,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Password login failed: {str(e)}")
            return None

    def get_token(self, id_token: str, device_id: str) -> Optional[Dict[str, Any]]:
        if not id_token or not device_id:
            print("Error: id_token and device_id are required")
            return None

        headers = self.headers_2.copy()
        headers['deviceId'] = device_id
        headers['Did'] = device_id

        api_body_2 = self.api_body_2_template.copy()
        api_body_2['idToken'] = id_token

        try:
            response = requests.post(
                self.api_url_2,
                json=api_body_2,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Token retrieval failed: {str(e)}")
            if hasattr(response, 'text'):
                print("Response content:", response.text)
            return None

    def full_login(self, mobile: str, password: str, device_id: str) -> bool:
        self.device_id = device_id
        self.mobile = mobile

        login_response = self.password_login(mobile, password, device_id)
        if not login_response:
            return False

        id_token = self._get_id_token_from_json(login_response)
        if not id_token:
            id_token = self._extract_id_token_from_response(login_response.text)
            if not id_token:
                print("No idToken found in password login response")
                return False

        token_response = self.get_token(id_token, device_id)
        print("Token response:", token_response)  # 调试信息

        if token_response:
            self.token_data = token_response
            print("Token response keys:", list(token_response.keys()))  # 查看实际返回的字段

            # 尝试多种可能的token字段名
            self.access_token = token_response.get('access_token') or token_response.get('token') or token_response.get \
                ('accessToken')
            if not self.access_token:
                print("Error: Cannot find token field in response")
                return False
            return True
        return False

    def get_auth_headers(self, extra_headers: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        if not self.access_token:
            raise ValueError("Not logged in. Please call full_login() first.")

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json; charset=utf-8',
            'deviceId': self.device_id,
            'Did': self.device_id,
            'os': 'iOS'
        }

        if extra_headers:
            headers.update(extra_headers)

        return headers

    def logout(self):
        self.access_token = None
        self.token_data = None
        self.device_id = None
        self.mobile = None
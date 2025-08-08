
import requests
import json
import re
from datetime import datetime, timedelta

# 全局变量存储 Token
ACCESS_TOKEN = None
REFRESH_TOKEN = None
TOKEN_EXPIRY = None

# API 端点配置
LOGIN_URL = "https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin"
TOKEN_EXCHANGE_URL = "https://api-uat.mos.csvw.com/mos/security/api/v1/app/token"
REFRESH_URL = "https://api-uat.mos.csvw.com/auth/refresh"  # 替换为实际的刷新接口

class TokenManager:
    @staticmethod
    def save_tokens(access_token, refresh_token=None, expiry=None):
        """保存 Token 到全局变量"""
        global ACCESS_TOKEN, REFRESH_TOKEN, TOKEN_EXPIRY
        ACCESS_TOKEN = access_token
        REFRESH_TOKEN = refresh_token
        TOKEN_EXPIRY = expiry

    @staticmethod
    def get_tokens():
        """获取当前 Token"""
        return ACCESS_TOKEN, REFRESH_TOKEN

    @staticmethod
    def clear_tokens():
        """清除 Token"""
        global ACCESS_TOKEN, REFRESH_TOKEN, TOKEN_EXPIRY
        ACCESS_TOKEN = None
        REFRESH_TOKEN = None
        TOKEN_EXPIRY = None

class AuthAPI:
    @staticmethod
    def login(username, password):
        """登录并获取 idToken，然后交换 access_token"""
        # 1. 调用登录接口获取 idToken
        headers = {"Content-Type": "application/json"}
        body = {
            "picContent": "",
            "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
            "mobile": username,
            "brand": "vw",
            "deviceType": "ios",
            "scope": "openid",
            "pwd": password,
            "picTicket": ""
        }

        try:
            login_response = requests.post(LOGIN_URL, json=body, headers=headers)
            login_response.raise_for_status()
            login_data = login_response.json()

            # 提取 idToken（根据实际API响应结构调整）
            id_token = login_data.get("data", {}).get("idToken") or login_data.get("id_token")
            if not id_token:
                # 尝试从响应文本中提取（如果API返回的是字符串而非JSON）
                match = re.search(r'"idToken":"([^"]*)"', login_response.text)
                id_token = match.group(1) if match else None

            if not id_token:
                raise ValueError("登录成功但未返回idToken")

            # 2. 用 idToken 交换 access_token
            if AuthAPI.exchange_token(id_token):
                print("登录成功，Token已保存")
                return True
            else:
                raise Exception("Token交换失败")

        except Exception as e:
            print(f"登录失败: {str(e)}")
            return False

    @staticmethod
    def exchange_token(id_token):
        """使用 idToken 交换 access_token"""
        headers = {
            'Host': 'api-uat.mos.csvw.com',
            'Accept': 'application/json',
            'Content-Type': 'application/json; charset=utf-8',
            'deviceId': 'F5A5DE5A8D484C8ABB876E74DD953A31',
            'Did': 'VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1',
            'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
            'OS': 'ios',
            'Accept-Language': 'zh'
        }

        body = {
            "idToken": id_token,
            "idTokenAT": "",
            "scope": "user",
            "consentTypeList": "app_privacy,app_agreement",
            "isNeedSign": "true"
        }

        try:
            response = requests.post(TOKEN_EXCHANGE_URL, json=body, headers=headers)
            response.raise_for_status()
            data = response.json()

            # 提取 access_token 和 refresh_token
            access_token = data.get("access_token") or data.get("accessToken")
            refresh_token = data.get("refresh_token") or data.get("refreshToken")
            expires_in = data.get("expires_in") or data.get("expiresIn")

            if not access_token:
                raise ValueError("Token交换成功但未返回access_token")

            # 计算过期时间（当前时间 + expires_in）
            expiry = datetime.utcnow() + timedelta(seconds=int(expires_in)) if expires_in else None
            TokenManager.save_tokens(access_token, refresh_token, expiry)
            print("Token交换成功")
            return True
        except Exception as e:
            print(f"Token交换失败: {str(e)}")
            return False

    @staticmethod
    def refresh_token():
        """强制刷新 access_token"""
        _, refresh_token = TokenManager.get_tokens()
        if not refresh_token:
            raise Exception("无refresh_token，无法刷新，请重新登录")

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {refresh_token}"
        }

        try:
            response = requests.post(REFRESH_URL, headers=headers)
            response.raise_for_status()
            data = response.json()

            new_access_token = data.get("access_token") or data.get("accessToken")
            new_refresh_token = data.get("refresh_token") or data.get("refreshToken")
            expires_in = data.get("expires_in") or data.get("expiresIn")

            if not new_access_token:
                raise ValueError("刷新成功但未返回新access_token")

            expiry = datetime.utcnow() + timedelta(seconds=int(expires_in)) if expires_in else None
            TokenManager.save_tokens(new_access_token, new_refresh_token or refresh_token, expiry)
            print("Token刷新成功")
            return True
        except Exception as e:
            print(f"刷新Token失败: {str(e)}")
            TokenManager.clear_tokens()
            return False

def make_request(method, url, **kwargs):
    """发送请求，自动处理Token过期"""
    access_token, _ = TokenManager.get_tokens()
    if not access_token:
        raise Exception("未登录，请先调用login()方法")

    # 检查Token是否即将过期（提前5分钟刷新）
    if TOKEN_EXPIRY and (TOKEN_EXPIRY - datetime.utcnow()) < timedelta(minutes=5):
        print("Token即将过期，尝试刷新...")
        if not AuthAPI.refresh_token():
            raise Exception("Token刷新失败，请重新登录")
        access_token = ACCESS_TOKEN  # 使用新Token

    # 添加Authorization头
    headers = kwargs.pop("headers", {})
    headers["Authorization"] = f"Bearer {access_token}"
    kwargs["headers"] = headers

    try:
        response = requests.request(method, url, **kwargs)
        response.raise_for_status()
        return response
    except requests.exceptions.HTTPError as err:
        if response.status_code == 401:
            print("Token过期或无效，尝试刷新...")
            if AuthAPI.refresh_token():
                # 刷新成功，重试请求
                kwargs["headers"]["Authorization"] = f"Bearer {ACCESS_TOKEN}"
                response = requests.request(method, url, **kwargs)
                response.raise_for_status()
                return response
            else:
                TokenManager.clear_tokens()
                raise Exception("Token刷新失败，请重新登录")
        raise err

# 示例使用流程
if __name__ == "__main__":
    # 1. 登录并获取Token
    if not AuthAPI.login("13370031820", "Abc123456"):
        print("登录失败，无法继续")
        exit(1)

    # 2. 使用Token调用其他API
    try:
        api_url = "https://api-uat.mos.csvw.com/mos/api/v1/user/sign/info?activityId=MOS_SX_Sign_1001&brand=vw&idpId=46837784-56ac-4e5a-a890-9653612b548f&type=center&userId=1927291925427142656"
        response = make_request("GET", api_url)
        print("API调用成功:", response.json())
    except Exception as e:
        print("API调用失败:", str(e))
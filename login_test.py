import requests
import json
from datetime import datetime

# 登录接口URL和凭据（这些应该从配置文件中读取）
URL = "https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin"
MOBILE = "13370031820"
PASSWORD = "Abc123456"

# 构造请求体（其他字段可能需要根据实际情况调整）
body = {
    "picContent": "",
    "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
    "mobile": MOBILE,
    "brand": "vw",
    "deviceType": "ios",
    "scope": "openid",
    "pwd": PASSWORD,
    "picTicket": ""
}

#录请求并处 发送登理响应
def test_login():
    response = requests.post(URL, json=body)
    result = {
        "timestamp": datetime.now().isoformat(),
        "status_code": response.status_code,
        "response_body": response.text
    }
    with open("login_test_result.json", "w") as f:
        json.dump(result, f, indent=4)
    if response.status_code == 200:
        print("Login successful!")
    else:
        print(f"Login failed with status code: {response.status_code}")

if __name__ == "__main__":
    test_login()
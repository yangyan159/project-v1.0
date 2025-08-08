
import requests

def login(username, password):
    """
    模拟用户登录的 API 请求
    :param username: 用户名
    :param password: 密码
    :return: 登录结果的 JSON 响应
    """
    # 假设登录 API 的 URL
    login_url = "https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin"

    # 请求头（根据实际 API 需求调整）
    headers = {
        "Content-Type": "application/json",
    }

    # 请求体（根据实际 API 需求调整）
    payload = {
        "mobile": "13370031820",
        "pwd": "Abc123456",
        "picContent": "",
    "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
    "brand": "vw",
    "deviceType": "ios",
    "scope": "openid",
    "picTicket": ""


    }

    try:
        # 发送 POST 请求
        response = requests.post(login_url, json=payload, headers=headers)


        # 检查响应状态码
        if response.status_code == 200:
            return response.json()  # 返回 JSON 格式的响应数据
        else:
            return {
                "errno": response.status_code,
                "errmsg": f"Login failed with status code: {response.status_code}"
            }
    except requests.exceptions.RequestException as e:
        return {
            "errno": -1,
            "errmsg": f"Request failed: {str(e)}"
        }
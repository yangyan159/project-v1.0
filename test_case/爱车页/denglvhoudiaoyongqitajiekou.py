
from base.mos_api import MOSLoginAPI
import requests

def test_login_and_api_call():
    mos_api = MOSLoginAPI()

    # 登录
    success = mos_api.full_login(
        mobile="13370031820",
        password="Abc123456",
        device_id="VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1"
    )

    print("Login success:", success)
    print("Access Token:", mos_api.access_token)
    print("Token data:", mos_api.token_data)

    assert success, "登录失败"
    assert mos_api.access_token, "未能获取access_token"

    # 调用API
    url = "https://api-uat.mos.csvw.com/mos/api/v1/user/sign/info"
    params = {
        "activityId": "MOS_SX_Sign_1001",
        "brand": "vw",
        "idpId": "46837784-56ac-4e5a-a890-9653612b548f",
        "type": "center",
        "userId": "1927291925427142656"
    }

    try:
        response = requests.get(
            url,
            headers=mos_api.get_auth_headers({'Accept': 'application/json'}),
            params=params
        )
        print("API Response status:", response.status_code)
        print("API Response content:", response.text)
        assert response.status_code == 200, "API调用失败"
    finally:
        mos_api.logout()
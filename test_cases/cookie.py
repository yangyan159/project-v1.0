
import requests

def add_address_liangjian(cookie, address_data):
    """
    亮健网添加地址
    :param cookie: 字典格式的cookie，如 {'sessionid': 'xxx', 'user_id': 'yyy'}
    :param address_data: 地址信息字典
    """
    url = "https://www.liangjian.com/api/address/add"  # 假设的API端点，需要确认

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Cookie": "; ".join([f"{k}={v}" for k, v in cookie.items()]),
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=address_data, headers=headers)
    return response.json()

# 示例使用
cookie = {"sessionid": "your_session_id", "user_id": "12345"}
address_data = {
    "receiver": "张三",
    "phone": "13800138000",
    "province": "广东省",
    "city": "广州市",
    "district": "天河区",
    "detail_address": "珠江新城123号",
    "is_default": 1
}
result = add_address_liangjian(cookie, address_data)
print(result)
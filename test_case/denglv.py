

import requests
import re

# 假设我们有两个API需要调用
api_url_1 = 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin'
api_url_2 = 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/token'

# 构造请求体
api_body_1 = {
    "picContent": "",
    "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
    "mobile": "13370031820",
    "brand": "vw",
    "deviceType": "ios",
    "scope": "openid",
    "pwd": "Abc123456",
    "picTicket": ""
}

api_body_2_template = {
    "idToken": "eyJhbGciOiJSUzI1NiIsImtpZCI6ImM1ZTE5MmY0LTA4OTktNDZhYi1iYWQ3LTIwYTY2YzBlMzRkOCJ9.eyJqdGkiOiI4YjQyMGRlYS0yZDkzLTQwOWYtYjQ5My1hNTYyNzg3MGNjMmEiLCJpc3MiOiJodHRwOi8vaWRwLWFwaS11YXQuY3N2dy5jb20vZXNjLXNzby9vaWRjZXgiLCJhdWQiOlsiVldHTUJCMDFDTlRVSTEiLCJWV0dNQkIwMUNOVFVJMiIsIlZXR01CQjAxQ05UVUkzIiwiVldHTUJCMDFDTkFQUDEiLCJWV0dNQkIwMUNOUFJMMSIsIjI5ODU2LWE2ZjItZmM2NmYiXSwiZXhwIjoxNzM1MTIwODczLCJpYXQiOjE3MzUxMTM2NzMsIm5iZiI6MTczNTExMzM3Mywic3ViIjoiNDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhmIiwiYW1yIjoicHdkIiwiY29yIjoiQ04iLCJ0eXBlIjoiaWRlbnRpdHkiLCJsZWUiOlsiU1ZXIl0sImp0dCI6ImlkX3Rva2VuIiwidmVyIjoiMS4wIiwibG9jYWxlIjoiemgtQ04ifQ.Ug_tf38EQiMOUWsa3s8Up8usJM05xYUh97xsxZ5zaMkKJEYQZneZiaKDGguzKZ2UjVneMFqf9pF_7UWaaJkaRfqnkreNKidukp3SYC6r8lA7vQn-QzmHxFoj9Trp6urqfki1ySLU_0Bz3959KJvpLibu3TcpRQ4RuBEIyuM7RIeQe4Fc_Odi07Mg_-XVjFWq3Z8LfTxIZCNhTQDkMiH73iNYRVFnEsiTyqzgUCnRDIuuM80yBnuIJcxuKR8lI1e3ugnikvXJhgQpEj0hY6hZ43sZ6qdNWKYkGt18j2_80-Bop-vz3sQ8cD9Ls2NgAYtoJyylCAYq0wbkrf1kZTB5rA",
    "idTokenAT": "",
    "scope": "user",
    "consentTypeList": "app_privacy,app_agreement",
    "isNeedSign": "true"
}

# 发送POST请求，并设置请求头以表明我们发送的是JSON数据
headers_1 = {
    'Content-Type': 'application/json'
}

 # 发送POST请求，并设置请求头以表明我们发送的是JSON数据
headers_2 = {
    'Host': 'api-uat.mos.csvw.com',
    'Accept': 'application/json',
    'Timestamp': '1735185982',
     'Nonce': '761C7BB832224725A044D1C09F20DE65',
'X-Tingyun'	:'c=A|qML6HB1SfvI;u=NDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhm',
'Content-Type'	:'application/json; charset=utf-8',
'deviceId':	'F5A5DE5A8D484C8ABB876E74DD953A31',
'Did':	'VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1',
'Connection':	'keep-alive',
'TraceId':'F5A5DE5A8D484C8ABB876E74DD953A31_sc_VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1_1733906297704',
'Content-Length':'1059',
'Cookie':'tfstk=feVSA0XZAw_PLC_rEeQqcfw8AicuVk1wvegLSydyJbh8OHEaYYpPEDybOoUnp7or8HebvoDr2zlrvSZ4S87nwT4LJmrbzQSowmZb-opyazbuOvZa8kMhrDoKAkzLU41N_z4otXFCb15ZQXwfd7ipYXp_1HdfbG5Ngz4otXIa4XfQUIgnDUdKpkKAMm0evXn-pnpxWmhKvkn-Hn3ERHKp9QLAl2mxvXhp1Qdju1mgPZydcDW1yVz-cBTbG0HWEznX9BFX_Yi9YmOp9Sg8uowlECSmhJaaaxgAOegbCrEn2zCBRqw_koMagnSPsho10AvBK0dKlLbflpvnzAQFiZeEIOk-oqSNlZ9URY3mlc7flpvneq0VbZ_XLy1..; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219375b38339695-00e854d779b6d128-744c1351-370944-19375b3833a19ce%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTkzNzViMzgzMzk2OTUtMDBlODU0ZDc3OWI2ZDEyOC03NDRjMTM1MS0zNzA5NDQtMTkzNzViMzgzM2ExOWNlIn0%3D%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%22%2C%22value%22%3A%22%22%7D%7D',
'User-Agent':'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
'OS':'ios',
'Accept-Language':'zh',
'Accept-Encoding':'gzip, deflate, br'
}

# 发送POST请求到第一个API，并设置正确的请求头和请求体
response_1 = requests.post(api_url_1, json=api_body_1, headers=headers_1)

# 检查第一个API的响应状态
if response_1.status_code == 200:
    # 提取第一个API响应中的数据
    data_from_api_1 = response_1.json()  # 假设响应是JSON格式

    print(f"Error calling second API: {data_from_api_1}")
    print(f"Error calling second API: {data_from_api_1.get('data').get('idToken')}")

    # 示例字符串
    text = 'This is a response with "idToken":"eyJhbGciOiJSUzI1NiIsImtpZCI6ImM1ZTE5MmY0LTA4OTktNDZhYi1iYWQ3LTIwYTY2YzBlMzRkOCJ9.eyJqdGkiOiI4YjQyMGRlYS0yZDkzLTQwOWYtYjQ5My1hNTYyNzg3MGNjMmEiLCJpc3MiOiJodHRwOi8vaWRwLWFwaS11YXQuY3N2dy5jb20vZXNjLXNzby9vaWRjZXgiLCJhdWQiOlsiVldHTUJCMDFDTlRVSTEiLCJWV0dNQkIwMUNOVFVJMiIsIlZXR01CQjAxQ05UVUkzIiwiVldHTUJCMDFDTkFQUDEiLCJWV0dNQkIwMUNOUFJMMSIsIjI5ODU2LWE2ZjItZmM2NmYiXSwiZXhwIjoxNzM1MTIwODczLCJpYXQiOjE3MzUxMTM2NzMsIm5iZiI6MTczNTExMzM3Mywic3ViIjoiNDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhmIiwiYW1yIjoicHdkIiwiY29yIjoiQ04iLCJ0eXBlIjoiaWRlbnRpdHkiLCJsZWUiOlsiU1ZXIl0sImp0dCI6ImlkX3Rva2VuIiwidmVyIjoiMS4wIiwibG9jYWxlIjoiemgtQ04ifQ.Ug_tf38EQiMOUWsa3s8Up8usJM05xYUh97xsxZ5zaMkKJEYQZneZiaKDGguzKZ2UjVneMFqf9pF_7UWaaJkaRfqnkreNKidukp3SYC6r8lA7vQn-QzmHxFoj9Trp6urqfki1ySLU_0Bz3959KJvpLibu3TcpRQ4RuBEIyuM7RIeQe4Fc_Odi07Mg_-XVjFWq3Z8LfTxIZCNhTQDkMiH73iNYRVFnEsiTyqzgUCnRDIuuM80yBnuIJcxuKR8lI1e3ugnikvXJhgQpEj0hY6hZ43sZ6qdNWKYkGt18j2_80-Bop-vz3sQ8cD9Ls2NgAYtoJyylCAYq0wbkrf1kZTB5rA" and other data.'

    # 正则表达式模式
    pattern = r'"idToken":"([^"]*)"'

    # 使用re.search()查找匹配项
    match = re.search(pattern, text)

    # 如果找到匹配项，提取值
    if match:
        id_token_value = match.group(1)
        print("Extracted idToken:", id_token_value)
    else:
        print("No idToken found.")

    # 从响应中提取令牌（替换'actual_token_key'为实际的键名）
    token_from_api_1 = data_from_api_1.get('data', {}).get('idToken')  # 使用.get()来避免KeyError
    if token_from_api_1:
        # 更新第二个API的请求体
        api_body_2 = api_body_2_template.copy()
        api_body_2['idToken'] = token_from_api_1   # 使用从第一个API获取的令牌

        # 发送POST请求到第二个API，并设置正确的请求头和请求体
        response_2 = requests.post(api_url_2, json=api_body_2, headers=headers_2)

        # 检查第二个API的响应状态
        if response_2.status_code == 200:
            data_from_api_2 = response_2.json()  # 处理第二个API的响应
            print(data_from_api_2)

            print(f"Error calling second API: {data_from_api_2}")  # 尝试打印响应状态码
            # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            # NameError: name 'response' is not defined. Did you mean: 'response_1'?
            # （翻译）变量名 'response' 未定义。你是否是想使用 'response_1'？
        else:
            print(f"Error calling second API: {response_2.status_code}, {response_2.text}")
    else:
        print("Error: Missing token in response from first API. Check the response content for the correct token key.")
else:
    print(f"Error calling first API: {response_1.status_code}, {response_1.text}")
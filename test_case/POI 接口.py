



import requests
import json



# 定义请求的URL
url = 'https://api-uat.mos.csvw.com/mos/navigation/api/v1/poi/app/search_by_category'

headers = {
    'Host': 'api-uat.mos.csvw.com',
    'Accept': 'application/json',
    'Authorization': 'Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6ImE2ZmE3OTc5LTMyMTEtNGQ1ZS05NjZkLTgyMjJjZGUyYjlhNCIsImhvcyI6IlZXIiwicm9sIjoiU0VDT05EQVJZX1VTRVIiLCJzdHlwIjoiVDMiLCJhdWQiOiJ3d3cuc3Z3LmNvbS5jbiIsInZpbiI6IkxTVlVCNkU0MUwyMDEwMDA0IiwidG50IjoidnciLCJleHAiOjE3Mzc2NTQ0OTMsImlhdCI6MTczNzYxMTI5MywicnQtaWQiOiJiNWY2ZjFiNC05NGE3LTQ2YTktYjM2ZS05MzYwYjFmMzc4MDkiLCJsY3MiOltdLCJqdGkiOiI3NTdiMTk3YS04NmIxLTRhMzMtYTBhMi01ODZlNDYyYjllMGQifQ.3DiPV_rh4Nvan22LaJQI64Xhzta82lS91oclSyf_H9XD6cngONnHgctQGPKu-td6Gbt8QVPaBakYkWwb0pEE-w',
    'Nonce': 'C2E5BC3B44DD4F6F88693F7ACCF60A44',
    'Timestamp': '1735783769358',
    'X-Tingyun': 'c=A|qML6HB1SfvI;u=NDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhm',
    'OS': 'iOS',
    'Accept-Language': 'zh',
    'Accept-Encoding': 'gzip, deflate, br',
    'Content-Type': 'application/json; charset=utf-8',
    'deviceId': 'F5A5DE5A8D484C8ABB876E74DD953A31',
    'Did': 'VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1',
    'TraceId': 'F5A5DE5A8D484C8ABB876E74DD953A31_1927291925427142656_VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1_1735783769359',
    'Connection': 'keep-alive',
    'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
    'Cookie': 'acw_tc=ac11000117357836539741772e8d895c6a209befd4ef876810022a301c51b2'

}
# 构造请求体
params = {
        "brand": "vw",
        "category ": "停车场",
        "latitude": "",
        "longitude": "",
        "pageIndex": "1",
        "pageSize": "20",
        "userId": "1927291925427142656",
        "vin": "LSVUJ6B26MN010893"
    }



# 发送GET请求
response = requests.post(url, json=params, headers=headers)

# 打印响应的状态码和内容
print("Response Status Code:", response.status_code)
print("Response Content:", response.content.decode('utf-8'))
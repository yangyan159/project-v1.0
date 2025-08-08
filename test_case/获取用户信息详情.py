import requests
import json

# 定义请求的URL
# url = 'https://api-uat.mos.csvw.com/mos/user/api/v5/customer/userInfo?userId=1927291925427142656&vin=BVWTDMW0B19061169'
url = 'https://api-uat.mos.csvw.com/mos/user/api/v5/customer/userInfo?userId=1927291925427142656&vin=LSVUJ6B26MN010893'

headers = {
    'Host': 'api-uat.mos.csvw.com',
    'Accept': 'application/json',
    # 'Authorization': 'Bearer',
    'Authorization': 'Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjE2OTQ3MWZjLWZkNDYtNDdjMC1hNzE3LWJlMjI4ODAyNmQ1NyIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQ0Mjk0OTkzLCJpYXQiOjE3NDQyNTE3OTMsInJ0LWlkIjoiOThkNjgyMzYtODFhZi00N2M4LWE5OTgtZWUxNDcyNGI3OWIzIiwibGNzIjpbXSwianRpIjoiOTk4MWY1MTctOThmMy00MDI3LWE4NDUtODFjY2UzODc1OTk5In0.GcNbFqwRRfrdysr3pSCe-QD_gUdlPee2eoRkDMOzTho_yKRR3KMy9h1lIncHeA5Cqcpul5l06embpqZkHYoxww',


                     # 'Authorization': 'Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjEwZGNjYTRiLThjZWUtNGI1ZS04ZWRhLTI4M2UzMzQ4ZTcwMyIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQ5NTI0NzYyLCJpYXQiOjE3NDk0ODE1NjIsInJ0LWlkIjoiMzBkNzllMDUtOWQ3Ni00ODg0LTlhNDQtODUwY2MxZTg0NDg3IiwibGNzIjpbXSwianRpIjoiNmZlY2FlZmMtYTlhMC00ZGExLWExODItZDQ4MGY0NDM0Y2U3In0.D4masvinFj0SCmKYCDTCygOgIshZJeGazXfld7koBY9Hh1pKaBApjiWDZRlsZQHrO_pIZ4wW3CI1CiariDTdtw',
 'Nonce': 'C2E5BC3B44DD4F6F88693F7ACCF60A44',
    'Timestamp': '1735783769358',
    'X-Tingyun': 'c=A|qML6HB1SfvI;u=NDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhm',
    'OS': 'iOS',
    'Accept-Language': 'zh',
    'Accept-Encoding': 'gzip, deflate, br',
    'Content-Type': 'application/json; charset=utf-8',
    'deviceId': 'F5A5DE5A8D484C8ABB876E74DD953A31',
    'Did': 'VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1',
    'TraceId': 'F5A5DE5A8D484C8ABB876E74DD953A31_1927291925427142656_VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.2_1735783769359 ',
    'Connection': 'keep-alive',
    'User-Agent': 'MosProject_Uat/0.0.2439331800 CFNetwork/1331.0.7 Darwin/21.4.0',
    'Cookie': 'acw_tc=ac11000117357836539741772e8d895c6a209befd4ef876810022a301c51b2'

}

# 发送GET请求
response = requests.get(url, headers=headers)

# 打印响应的状态码和内容
print("Response Status Code:", response.status_code)
print("Response Content:", response.content.decode('utf-8'))
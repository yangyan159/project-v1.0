

import requests
import json

# 定义请求的URL
url = 'https://api-uat.mos.csvw.com/mos/dealer-maintenance/api/v1/availablePeriodsList?dealerCode=2201503&date=2025-3-29'



headers = {
    'Accept': 'application/json;charset=utf-8',
    'Content-Type': 'application/json',
    'Accept-Language': 'zh_CN',
    'Nonce':'b5107c1b55044688aea5820e2d4fc545',
    'Did':'VW_APP_phone_ba69c21d64d9479f8cae75b647688af0_OpenHarmony-5.0.1.73(Beta2)_1.0.0',
    'TraceId':'3d190c0dbb71448d99346ea2c7238a8a_2237795199090405376_VW_APP_phone_ba69c21d64d9479f8cae75b647688af0_OpenHarmony-5.0.1.73(Beta2)_1.0.0_1742550759093',
    'Timestamp':'1742550759094',
    'OS':'android',
    'Authorization':'Bearer eyJhbGciOiJSUzI1NiIsImtpZCI6ImM1ZTE5MmY0LTA4OTktNDZhYi1iYWQ3LTIwYTY2YzBlMzRkOCJ9.eyJqdGkiOiI5YzFlOTYzMi0xNDdiLTQxYzItYWJhNC03NTQxNzZiMDExM2EiLCJpc3MiOiJodHRwOi8vaWRwLWFwaS11YXQuY3N2dy5jb20vZXNjLXNzby9vaWRjZXgiLCJhdWQiOlsiVldHTUJCMDFDTlRVSTEiLCJWV0dNQkIwMUNOVFVJMiIsIlZXR01CQjAxQ05UVUkzIiwiVldHTUJCMDFDTkFQUDEiLCJWV0dNQkIwMUNOUFJMMSIsIjI5ODU2LWE2ZjItZmM2NmYiXSwiZXhwIjoxNzQyNzg4Mzg5LCJpYXQiOjE3NDI3ODExODksIm5iZiI6MTc0Mjc4MDg4OSwic3ViIjoiNDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhmIiwiYW1yIjoicHdkIiwiY29yIjoiQ04iLCJ0eXBlIjoiaWRlbnRpdHkiLCJsZWUiOlsiU1ZXIl0sImp0dCI6ImlkX3Rva2VuIiwidmVyIjoiMS4wIiwibG9jYWxlIjoiemgtQ04ifQ.XXyaPMkP24JkOwpNW7cpZaAIK2hZdlP0DZX3mUxo9sn7plGvpyeCD2FKCpvYkEg09UfbTseYoBN-ZNAS7j1nealDnT1YFQs6DpcARAA2dsmvw5LvFeBYryqH02XjmVsKNyO7WZXqW2LNe7eu5X-bgfI2xjtxG5daVxiCC9j0OtNZ5VV-wN_W1fp02-281i3JH9XDUAD75dtnjlTuCX-jDMIJiN6OJjvrR32bUWXB3UeriimiNznDTRB4TLoqe-pIu2s4qBzSdQX61etXRT-WGN0rOgyAmo-lJYVdpuKxpKGVdAZzIjkB0k_-Dal4BsDAhUggzqbUbB0qAWdXyexunQ',
    'X-COP-accessToken':'58tOXGygRNkAF9lwHHA-iIU_XdsjqJ2l'
 }


# 发送GET请求
response = requests.get(url, headers=headers)
print(json.dumps(url))

# 打印响应的状态码和内容
print("Response Status Code:", response.status_code)
print("Response Content:", response.content.decode('utf-8'))



import requests
import yagmail
import schedule
import time

# 接口自动化测试
def run_api_tests():
    results = []

    # 测试接口 1
    payload = {
    "picContent": "",
    "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
    "mobile": "13370031820",
    "brand": "vw",
    "deviceType": "ios",
    "scope": "openid",
    "pwd": "Abc123456",
    "picTicket": ""
    }
    headers1 = {
        'Content-Type': 'application/json'
    }

    response1 = requests.post('https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin',json=payload,headers=headers1)
    results.append({
        'url': 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin',
        'status_code': response1.status_code,
        'result': 'Pass' if response1.status_code == 200 else 'Fail'
    })
    response_data = response1.json()
    # # 获取 id_token
    # id_token = response_data.get('id_token')
    # print("id_token:", id_token)
    # 从接口1响应中提取idToken
    response_data1 = response1.json()
    id_token = response_data1.post('id_token')
    if not id_token:
        results.append({'error': '无法从接口1响应中提取idToken'})
        return results

    # 测试接口 2
    payload2 = {
        "idToken": "id_token",
        "idTokenAT": "",
        "scope": "user",
        "consentTypeList": "app_privacy,app_agreement",
        "isNeedSign": "true"
    }
    response2 = requests.post('https://api-uat.mos.csvw.com/mos/security/api/v1/app/token', json=payload)
    results.append({
        'url': 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/token',
        'status_code': response2.status_code,
        'result': 'Pass' if response2.status_code == 200 else 'Fail'
    })

    return results

# 发送邮件
def send_email(results):
    subject = "接口自动化测试报告"
    body = "以下是接口自动化测试结果：\n\n"
    for result in results:
        body += f"URL: {result['url']}, Status Code: {result['status_code']}, Result: {result['result']}\n"

    yag = yagmail.SMTP(user='13370072861@163.com', password='Z6WP44hj')
    yag.send(to='13370072861@163.com', subject=subject, contents=body)
    print("邮件发送成功！")

# 定时任务
def job():
    print("开始运行接口自动化测试...")
    results = run_api_tests()
    print("测试完成，发送邮件...")
    send_email(results)
    print("任务完成！")

# 每天早上 8 点运行任务
schedule.every().day.at("13:26").do(job)

# 保持脚本运行
while True:
    schedule.run_pending()
    time.sleep(1)
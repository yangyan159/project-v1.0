

import os
import requests
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.header import Header
from datetime import datetime  # 直接从datetime模块导入datetime，不需要再导入time模块，因为未使用

# 注意：下面的import requests是重复的，因为已经在文件顶部导入过，这里应该删除
# import requests

# 登录并生成报告的函数
def run_login_and_generate_report():
    try:
        # 登录API的URL
        url = 'https://api-uat.mos.csvw.com/mos/security/api/v1/app/actions/pwdlogin'
        # 构造请求体
        body = {
            # 请求体内容，包括设备信息、手机号、密码等
            # 注意：这里的密码和其他敏感信息应该使用更安全的方式存储和传输
            "picContent": "",
            "deviceId": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1",
            "mobile": "13370031820",
            "brand": "vw",
            "deviceType": "ios",
            "scope": "openid",
            "pwd": "Abc123456",
            "picTicket": ""
        }
        # 设置请求头，表明发送的是JSON数据
        headers = {'Content-Type': 'application/json'}

        # 发送POST请求
        response = requests.post(url, json=body, headers=headers)
        response.raise_for_status()  # 如果请求失败，将抛出HTTPError异常

        # 生成一个HTML报告文件
        reports = "report.html"
        with open(reports, 'w', encoding='utf-8') as f:  # 指定编码为utf-8，避免中文乱码
            f.write("<html><body><h1>测试报告</h1></body></html>")

        return reports
    except requests.RequestException as e:
        print(f"登录或报告生成失败: {e}")
        return None

# 发送邮件并附带报告的函数
def send_email_with_report(report_path):
    try:
        # 读取报告内容
        with open(report_path, 'rb') as f:
            mail_body = f.read()

        # SMTP 服务器设置
        # smtp_server = 'smtp.mail.163.com'  # SMTP服务器地址
        smtp_server = 'smtp.163.com'  # SMTP服务器地址
        smtp_port = 25  # SMTP服务器端口，通常用于TLS加密连接
        sender_email = '13370072861@163.com'  # 发送者邮箱地址
        sender_password = 'APcRQnKFv8XiCDx3'  # 发送者邮箱密码或应用专用密码
        receivers = ['13370072861@163.com']  # 接收者邮箱地址列表

        # 构造邮件对象
        msg = MIMEMultipart('mixed')
        msg['Subject'] = Header('每日测试报告', 'utf-8')  # 设置邮件主题，支持中文
        msg['From'] = sender_email
        msg['To'] = ','.join(receivers)

        # 添加邮件正文（纯文本）
        text_plain = MIMEText("请查看附件中的每日测试报告。", 'plain', 'utf-8')
        msg.attach(text_plain)

        # 添加附件（HTML报告）
        att = MIMEText(mail_body, 'base64', 'utf-8')
        att["Content-Type"] = 'application/octet-stream'
        att['Content-Disposition'] = 'attachment; filename="report.html"'
        msg.attach(att)

        # 连接到SMTP服务器并发送邮件
        with smtplib.SMTP(smtp_server, smtp_port) as smtp:
            smtp.starttls()  # 启动TLS加密

            smtp.connect(smtp_server, smtp_port)
            smtp.login(sender_email, sender_password)  # 登录邮箱
            smtp.sendmail(sender_email, receivers, msg.as_string())  # 发送邮件
        print("邮件发送成功")

    except Exception as e:
        print(f"发送邮件时发生错误: {e}")

# 主函数，检查当前时间并执行相应操作
def main():
    # 获取当前时间
    now = datetime.now()
    # 检查是否为下午14点45分（假设脚本需要在该时间执行）
    # 注意：这里的时间设置应该根据您的实际需求进行调整
    if now.hour == 10 and now.minute > 5 :
    # if now.hour == 16 and now.minute == 5 and now.second == 0:
        report = run_login_and_generate_report()
        if report:
            send_email_with_report(report)
    else:
        print("当前时间不是下午16点03分，脚本未执行任何操作。")

# 脚本入口点
if __name__ == "__main__":
    main()
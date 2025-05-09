

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import json

# 从配置文件中读取电子邮件设置（这里作为示例，直接硬编码了）
SMTP_SERVER = "smtp.163.com"
SMTP_PORT = 465  # 使用SSL时通常为465
EMAIL_FROM = "13370072861_email@163.com"
EMAIL_PASS = "Z6WP44hj_email_password"  # 注意：这里应该是应用密码，如果启用了双因素认证
EMAIL_TO = "13370072861_email@163.com"

def send_email(subject, body):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_FROM
    msg['To'] = EMAIL_TO
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        server.login(EMAIL_FROM, EMAIL_PASS)
        server.sendmail(EMAIL_FROM, [EMAIL_TO], msg.as_string())
        server.quit()
        print("邮件发送成功！")
    except smtplib.SMTPException as e:
        print(f"邮件发送失败：{e}")

def send_login_test_report():
    with open("login_test_result.json", "r") as f:
        test_result = json.load(f)
    report = f"""
    Login Test Report
    =================
    Timestamp: {test_result["timestamp"]}
    Status Code: {test_result["status_code"]}
    Response Body:
    {test_result["response_body"]}
    """
    send_email("Login Test Report", report)

if __name__ == "__main__":
    send_login_test_report()
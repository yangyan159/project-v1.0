#!/usr/bin/env python
# -*- coding: utf-8 -*-
# fileName: run_email.py
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
import smtplib
import os

# 定义发邮件
def send_mail(file_path):
    try:
        # 获取文件名
        file_name = os.path.basename(file_path)
        # 尝试打开文件并读取内容
        with open(file_path, 'rb') as f:
            mail_body = f.read()

        # SMTP 服务器设置
        smtpserver = 'smtp.163.com'
        smtp_port = 25
        # 设置登录邮箱的账号和授权密码
        user = '13370072861@163.com'
        password = "Z6WP44hj"
        sender = user
        # 可添加多个收件人的邮箱
        receives = ['13370072861@163.com']
        # 构造邮件对象
        msg = MIMEMultipart('mixed')
        # 定义邮件的标题
        subject = '接口自动化测试报告'
        # HTML邮件正文，定义成字典（这里实际上不是字典，是设置邮件头）
        msg['Subject'] = Header(subject, "utf-8")
        msg['From'] = sender
        msg['To'] = ','.join(receives)
        # 构造文字内容
        text_plain = MIMEText("附件是最新的接口自动化测试报告，请查看", 'html', 'utf-8')
        msg.attach(text_plain)
        # 构造附件
        text_attr = MIMEText(mail_body, 'base64', 'utf-8')
        text_attr["Content-Type"] = 'application/octet-stream'
        # 注意：filename后面的等号两边不能有空格
        text_attr['Content-Disposition'] = f'attachment; filename="{file_name}"'
        msg.attach(text_attr)

        # 邮箱设置时勾选了SSL加密连接，进行防垃圾邮件，SSL协议端口号要使用465
        smtp = smtplib.SMTP(smtpserver, smtp_port)
        smtp.starttls()  # 启用STARTTLS加密
        # smtp = smtplib.SMTP_SSL(smtpserver, 587)
        # 登录邮箱的账号和授权密码
        smtp.login(user, password)

        print("开始发送邮件...")
        # 开始进行邮件的发送，msg表示已定义的邮件对象
        smtp.sendmail(sender, receives, msg.as_string())
        smtp.quit()
        print("已发送邮件")

    except FileNotFoundError:
        print("指定的文件未找到。")

    except smtplib.SMTPAuthenticationError:
        print("SMTP 错误：认证失败，请检查用户名和密码。")

    except smtplib.SMTPException as e:
        print(f"SMTP 错误：{e}")

    except Exception as e:
        print(f"发生了一个未知错误：{e}")

if __name__ == "__main__":
    report = "D:/自动化/report/report.html"
    send_mail(report)
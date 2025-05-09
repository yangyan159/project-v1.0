#
# # -*- coding: utf-8 -*-
# '''
# @author: liudinglong
#
# @software: pycharm
#
# @file:  run_main.py
#
# @time: 2025/2/18 0023 13:46
#
# '''
#
# import time ,sys
#
# # 引用模块路径
# sys.path.append('./testcase')
# sys.path.append('./db_fixture')
# from common.HTMLTestRunner3 import HTMLTestRunner
# from unittest import defaultTestLoader
# from db_init import data_init
#
# # 指定测试用例为当前文件夹下的 interface 目录
# test_dir = './testcase'
# # 自动获取interface 目录下的测试用例
# testsuit = defaultTestLoader.discover(test_dir, pattern='*test.py')
#
# if __name__ == '__main__':
#     # 初始化接口测试数据
#     data_init.init_data()
#     # 获取当前时间
#     now = time.strftime("%Y-%m-%d %H_%M_%S")
#     # 定制报告名称
#     filename = './report/' + now + '_result.html'
#     # 向报告写入测试结果数据
#     fp = open(filename, 'wb')
#     runner = HTMLTestRunner(stream=fp,
#                             title='接口自动化测试报告',
#                             description='运行环境：环境：windows 10 浏览器：chrome 语言： Python3')
#     # 运行测试集
#     runner.run(testsuit)
#     # 关闭报告文件
#     fp.close()

import requests
import json
from datetime import datetime

# 测试结果存储
test_results = []

def run_test():
    # 测试 1
    response = requests.get('https://api.example.com/users/1')
    result = {
        'name': 'test_status_code',
        'status': 'Pass' if response.status_code == 200 else 'Fail',
        'message': f"预期状态码 200，实际状态码 {response.status_code}"
    }
    test_results.append(result)

    # 测试 2
    data = response.json()
    result = {
        'name': 'test_response_body',
        'status': 'Pass' if data.get('name') == 'John Doe' else 'Fail',
        'message': f"预期 name 为 John Doe，实际为 {data.get('name')}"
    }
    test_results.append(result)

def generate_report():
    report = {
        'timestamp': datetime.now().isoformat(),
        'results': test_results
    }
    with open('test_report.json', 'w') as file:
        json.dump(report, file, indent=4)

# 运行测试并生成报告
run_test()
generate_report()
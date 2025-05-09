
import pytest
import config  # 确保 config.py 中有 read_data 函数
import pandas as pd
import os
import json
import base.api_requests

# 构建相对于测试脚本的路径到 test_data 文件夹
TEST_DATA_DIR = os.path.join(os.path.dirname(__file__), 'test_data')

def load_json_data(file_name):
    # 加载 JSON 数据
    file_path = os.path.join(TEST_DATA_DIR, file_name)
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

# 使用 fixture 准备测试数据
@pytest.fixture(scope="module")
def test_data():
    """
    从 Excel 文件中读取测试数据，并返回一个测试数据列表。
    """
    # 初始化配置（确保 config.read_data() 存在）
    config_data = config.read_data()

    # 读取Excel文件
    file_path = os.path.join(TEST_DATA_DIR, 'testjiekou.xlsx')
    df = pd.read_excel(file_path)

    # 将 Excel 数据转换为字典列表
    test_cases_list = []
    for _, row in df.iterrows():
        test_case = {
            "case_id": row['case_id'],
            "case_name": row['case_name'],
            "method": row['method'],
            "url": row['url'],
            "params": row['params'],
            "json_data": json.loads(row['json_data']) if pd.notna(row['json_data']) else None,
            "expected_status": int(row['expected_status'])
        }
        test_cases_list.append(test_case)

    return test_cases_list

# 参数化测试函数
def test_api_request(test_data):
    """
    测试接口请求，验证响应状态码是否符合预期。
    """
    for test_case in test_data:
        print("用例ID:", test_case["case_id"])
        print("用例名称:", test_case["case_name"])
        print("请求方式:", test_case["method"])
        print("请求地址:", test_case["url"])
        print("URL参数:", test_case["params"])
        print("Json参数:", test_case["json_data"])
        print("预期状态码:", test_case["expected_status"])

        # 发送请求
        response = base.api_requests.send_request(
            method=test_case["method"],
            url=test_case["url"],
            params=test_case["params"],
            json=test_case["json_data"]
        )
        print()
        # 断言响应状态码
        assert response.status_code == test_case["expected_status"], \
            f"实际状态码 {response.status_code} 不等于预期状态码 {test_case['expected_status']}"
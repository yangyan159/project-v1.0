import pytest
import config  # 假设 config 模块中有 read_data 函数
import excel_data
import base.api_requests
import pandas as pd
import test_data
# test_demo1.py
import os
import json

# 构建相对于测试脚本的路径到 test_data 文件夹
TEST_DATA_DIR = os.path.join(os.path.dirname(__file__), 'test_data')


def load_json_data(file_name):
    # 加载 JSON 数据
    file_path = os.path.join(TEST_DATA_DIR, file_name)
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data


def test_example():
    # 假设 test_data 文件夹中有一个名为 example.json 的文件
    data = load_json_data('testjiekou.xlsx')
    # 在这里编写测试逻辑，使用加载的数据
    assert data['key'] == 'value'  # 示例断言


# 运行 pytest 时，pytest 将自动发现这个测试函数并运行它





# 使用 fixture 准备测试数据
@pytest.fixture(scope="module")
def test_data():
    """
    从 Excel 文件中读取测试数据，并返回一个测试数据列表。
    每个测试数据项是一个字典，包含用例的详细信息。
    """
    # 初始化配置
    config_data = config.read_data()  # 直接调用 config 模块中的函数

     # 读取Excel文件
    file_path = 'D:/自动化/test_data/testjiekou.xlsx'
    df = pd.read_excel(file_path)  # 加载数据到DataFrame

     # 获取用例数据
    excel_data_list = excel_data.get_excel_data('test_data', 'jiekou.xlsx')

    # 将 Excel 数据转换为字典列表，方便使用
    test_cases_list = []
    for _, row in df.iterrows():
        test_case = {
            "case_id": row[0],
            "case_name": row[1],
            "method": row[2],
            "url": row[3],
            "params": row[4],
            "json_data": row[5],
            "expected_status": int(row[-1])  # 预期状态码
        }
        test_cases_list.append(test_case)
    return test_cases_list

    # # 将 Excel 数据转换为字典列表，方便使用
    # test_cases_list = []
    # for _, row in df.iterrows():
    #    test_case = {
    #     "case_id": row['case_id'],
    #     "case_name": row['case_name'],
    #     "method": row['method'],
    #     "url": row['url'],
    #     "params": row['params'],
    #     "json_data": eval(row['json_data']) if pd.notna(row['json_data']) else None,  # 注意：使用 eval 有安全风险
    #     "expected_status": int(row['expected_status'])  # 预期状态码
    # }
    #    test_cases_list.append(test_case)




# 参数化测试函数
def test_api_request(test_data):
    """
    测试接口请求，验证响应状态码是否符合预期。
    """
    for test_case in test_data:
        # 打印测试用例信息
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

        # 断言响应状态码
        assert response.status_code == test_case["expected_status"], \
            f"实际状态码 {response.status_code} 不等于预期状态码 {test_case['expected_status']}"
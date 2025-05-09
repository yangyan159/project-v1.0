
import pytest
import csv
from pathlib import Path

# 参数化测试数据读取
def pytest_generate_tests(metafunc):
    if "test_data" in metafunc.fixturenames:
        data_file = Path(__file__).parent / "data" / "test_data.csv"
        with open(data_file, mode='r') as file:
            reader = csv.DictReader(file)
            test_data = [row for row in reader]
        metafunc.parametrize("test_data", test_data, ids=[f"Test case { i +1}" for i in range(len(test_data))])

# 测试函数
def test_login(test_data):
    """
    参数化登录测试
    """
    username = test_data['username']
    password = test_data['password']
    expected = test_data['expected_result']

    # 这里替换为实际的测试逻辑
    # 示例逻辑：检查用户名和密码是否非空
    result = "success" if username and password else "failure"

    assert result == expected, f"测试失败: username={username}, password={password}, expected={expected}, actual={result}"
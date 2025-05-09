


import allure
import pytest
import pandas as pd
import os
import logging
from somewhere.api_request import apiRequest  # 假设这是你的 API 请求模块

logger = logging.getLogger(__name__)

# 从 Excel 文件中读取测试用例数据
def load_test_cases_from_excel(file_path):
    df = pd.read_excel(file_path)
    test_cases = []
    for _, row in df.iterrows():
        test_case = {
            "url": row['url'],
            "method": row['method'],
            "validate": [
                {"check": row['check'], "comparator": row['comparator'], "expect": row['expect']}
                # 如果有多行断言，可以在这里扩展逻辑，或者将 Excel 表格设计为每个断言一行
                # 并在读取时进行适当处理
            ]
            # 如果有多个断言，可以考虑将 validate 列表扩展为多行数据的集合
        }
        # 如果每个用例有多个断言，可以重构此部分以支持多行断言
        # 例如，可以预处理 DataFrame，将每个用例的多行断言合并到一个列表中
        test_cases.append(test_case)
    return test_cases

# 加载测试用例
# testCaseData = {"testcase": load_test_cases_from_excel('test_cases.xlsx')}    # 从'test_cases.xlsx'文件中加载测试用例
current_dir = os.path.dirname(os.path.abspath(__file__))  # 获取当前脚本所在目录
file_path = os.path.join(current_dir, 'test_cases.xlsx')  # 拼接绝对路径
testCaseData = {"testcase": load_test_cases_from_excel(file_path)}


@allure.feature('测试GET请求模块')
class TestRequestOne:
    @allure.title('api_url')
    @allure.testcase('测试地址：https://www.kdocs.cn/l/cjwXxFcJn3iN?from=docs&reqtype=kdocs&startTime=1744598311748')  # 这里的链接可以是文档或需求说明的链接
    @pytest.mark.parametrize('case_data', testCaseData['testcase'])
    @pytest.mark.parametrize("case_data", ["case_data0", "case_data1"])  # 参数化示例
    @allure.title("测试用例: {case_data}")  # 动态标题（自动填充参数化值）
    def test_api_request(self, case_data):
        with allure.step("步骤1: 发送请求"):
            print(f"模拟发送请求，数据: {case_data}")  # 替换为实际请求代码
        with allure.step("步骤2: 验证结果"):
            assert True  # 替换为实际断言
    def test_api_request(self, case_data):
        try:
            baseurl = case_data.get("url", "")
            method = case_data.get("method", "GET").upper()
            api_response = apiRequest.api_request(baseurl, method=method)  # 假设 apiRequest 支持 method 参数
            api_response_data = api_response.json()

            # 执行断言（这里简化为示例，实际中你可能需要遍历 case_data['validate']）
            for case_validate in case_data.get('validate', []):
                # 假设有一个通用的断言函数 comparatorsTest.comparators_Assert
                # 这里需要你根据实际情况实现或调用现有的断言逻辑
                logger.info('断言期望相关参数：check：{},comparator：{},expect：{}'.format(
                    case_validate['check'], case_validate['comparator'], case_validate['expect']))
                # 示例：假设 comparatorsTest.comparators_Assert 是一个可用的断言函数
                # comparatorsTest.comparators_Assert(api_response, case_validate['check'], case_validate['comparator'], case_validate['expect'])
                # 由于这是示例，我们仅记录日志
                logger.info('假设断言成功，因为这是一个示例')

        except Exception as e:
            logger.exception('测试用例请求失败  ，原因：{}'.format(e))
            raise AssertionError("请求失败") from e
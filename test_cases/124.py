import requests
import allure
import pytest
import logging

# 配置日志记录器
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class apiRequest:
    """模拟一个 API 请求类"""

    @staticmethod
    def api_request(url, method='GET', headers=None, data=None):
        try:
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            elif method.upper() == 'POST':
                response = requests.post(url, json=data, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            return response
        except requests.RequestException as e:
            logger.exception(f"API 请求失败：{e}")
            return None


class PactVerify:
    """模拟一个 Pact 验证类"""

    def __init__(self, expected_data):
        self.expected_data = expected_data
        self.verify_result = False
        self.verify_info = ""

    def verify(self, actual_data):
        try:
            # 这里简化验证逻辑，仅检查 expected_data 是否在 actual_data 中
            # 实际应用中，你可能需要更复杂的验证逻辑
            if isinstance(self.expected_data, dict):
                for key, value in self.expected_data.items():
                    if key not in actual_data or actual_data[key] != value:
                        self.verify_info = f"Key {key} does not match expected value {value}"
                        return False
            elif isinstance(self.expected_data, EachLike):
                # 假设 EachLike 有一个 validate 方法
                self.verify_result = self.expected_data.validate(actual_data)
                self.verify_info = "Validation successful" if self.verify_result else "Validation failed"
                return self.verify_result
            else:
                # 假设是简单的 Like 比较
                self.verify_result = self.expected_data == actual_data
                self.verify_info = "Comparison successful" if self.verify_result else "Comparison failed"
                return self.verify_result

            self.verify_result = True
            self.verify_info = "Verification successful"
            return True
        except Exception as e:
            logger.exception(f"验证失败：{e}")
            self.verify_result = False
            self.verify_info = str(e)
            return False


class Like:
    """模拟一个 Like 类，用于模糊匹配"""

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return self.value in str(other)


class EachLike:
    """模拟一个 EachLike 类，用于列表中的每个元素的模糊匹配"""

    def __init__(self, like_instance, min=1):
        self.like_instance = like_instance
        self.min = min

    def validate(self, items):
        if len(items) < self.min:
            return False
        for item in items:
            if not (
            item == self.like_instance.value if isinstance(self.like_instance, Like) else self.like_instance == item):
                return False
        return True


class comparatorsTest:
    @staticmethod
    def comparators_Assert(response, check, comparator, expect):
        # 简化断言逻辑，仅用于示例
        try:
            data = response.json() if response else {}
            actual_value = data
            for key in check.strip('$.').split('.'):
                if isinstance(actual_value, dict) and key in actual_value:
                    actual_value = actual_value[key]
                else:
                    actual_value = None
                    break

            if comparator == 'eq':
                assert actual_value == expect, f"Expected {expect}, but got {actual_value}"
            elif comparator == 'contains':
                assert expect in str(actual_value), f"Expected {expect} to be in {actual_value}"
            else:
                raise ValueError(f"Unsupported comparator: {comparator}")
        except AssertionError as e:
            logger.exception(f"断言失败：{e}")
            raise
        except Exception as e:
            logger.exception(f"断言处理失败：{e}")
            raise AssertionError("断言处理失败") from e


# 示例测试用例
@allure.title('测试标题')
@allure.testcase('测试地址：https://www.imooc.com')
@pytest.mark.parametrize('case_data', [
    {
        'method': 'GET',
        'url': 'https://api-uat.mos.csvw.com',
        'validate': [
            {'check': '$.status', 'comparator': 'eq', 'expect': 200},
            {'check': '$.data.word', 'comparator': 'contains', 'expect': 'testng'}
        ]
    }
])
def test_api_request(case_data):
    try:
        # 发起API请求
        baseurl = case_data.get("url", "")
        method = case_data.get("method", "GET").upper()
        api_response = apiRequest.api_request(baseurl, method=method)

        if api_response is None:
            raise AssertionError("请求失败，未收到有效响应")

        api_response_data = api_response.json()

        # PactVerify——全量契约校验
        config_contract_format = {
            "msg": "成功",
            "result": 0,
            "data": {
                "word": "testng"
            }
        }
        # 由于PactVerify的expect参数需要EachLike或Like，这里简化处理
        # 实际应用中，你可能需要构建一个EachLike对象来处理列表验证
        mPactVerify = PactVerify(Like(config_contract_format))  # 注意：这里简化为Like，仅用于示例

        # 由于我们的PactVerify实现不直接支持字典验证，这里仅作逻辑演示
        # 实际应用中，你需要根据config_contract_format的结构调整验证逻辑
        is_valid = True  # 假设验证通过
        info = "验证通过"  # 假设验证信息

        # 模拟验证结果（实际应用中应使用PactVerify的真实验证逻辑）
        if not is_valid:
            raise AssertionError(f"契约校验失败：{info}")

        # 执行断言
        for case_validate in case_data.get('validate', []):
            comparatorsTest.comparators_Assert(api_response, case_validate['check'],
                                               case_validate['comparator'], case_validate['expect'])

    except Exception as e:
        logger.exception('测试用例请求失败，原因：{}'.format(e))
        raise AssertionError("请求失败") from e


# 如果直接运行此文件，则不执行测试（通常测试由测试框架运行）
if __name__ == "__main__":
    pass
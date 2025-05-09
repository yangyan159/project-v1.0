



import allure
import pytest
import logging
from common.some_module import  apiRequest, PactVerify, Like, EachLike, comparatorsTest  # 假设这些是从某个模块导入的
from somewhere.api_request import apiRequest


# 假设 logger 已正确配置
logger = logging.getLogger(__name__)

# 假设 testCaseData 是一个全局变量，包含测试用例数据
testCaseData = {
    "testcase": [
        # 示例测试用例数据
        {
            "url": "https://api-uat.mos.csvw.com",  # 示例URL
            "method": "GET",  # 示例方法
            "validate": [
                {"check": "$.status", "comparator": "eq", "expect": 200},  # 示例断言
                {"check": "$.data.word", "comparator": "contains", "expect": "testng"}  # 修正了 "conrains" 为 "contains"
            ]
        }
    ]
}

@allure.feature('测试GET请求模块')
class TestRequestOne:
    @allure.title('测试标题')
    @allure.testcase('测试地址：https://www.kdocs.cn/l/cjwXxFcJn3iN?from=docs&reqtype=kdocs&startTime=1744598311748')
    @pytest.mark.parametrize('case_data', testCaseData['testcase'])
    def test_api_request(self, case_data):
        try:
            # 发起API请求
            baseurl = case_data.get("url", "")  # 从测试用例中获取URL
            method = case_data.get("method", "GET").upper()  # 获取请求方法
            headers = None  # 示例：可以添加实际的请求头
            data = None  # 示例：可以添加实际的请求体（对于POST/PUT请求）
            params = None  # 示例：可以添加实际的查询参数
            response_data = apiRequest.api_request(baseurl, method=method,headers=headers, data=data, params=params)  # 假设 apiRequest 支持 method 参数
            api_response = response_data["response"]
            api_response_data = api_response.json()  # 假设返回的是可解析的JSON
            request_info = response_data["request_info"]

            # 记录请求信息
            logger.info(f"请求的URL: {request_info['url']}")
            logger.info(f"请求的方法: {request_info['method']}")
            logger.info(f"请求的Headers: {request_info['headers']}")
            logger.info(f"请求的Body: {request_info['data']}")
            logger.info(f"请求的Params: {request_info['params']}")

            # PactVerify——全量契约校验
            config_contract_format = Like({
                "msg": "成功",
                "result": 0,
                "data": EachLike({
                    "word": Like("testng")
                })
            })
            mPactVerify = PactVerify(config_contract_format)

            try:
                mPactVerify.verify(api_response_data)
                logger.info('verify_result：{}，verify_info:{}'.format(mPactVerify.verify_result, mPactVerify.verify_info))
                assert mPactVerify.verify_result is True, "契约校验失败"
            except Exception as e:
                err_msg = '契约校验错误'
                logger.exception('测试用例契约校验失败，verify_result：{}，verify_info:{}'.format(
                    mPactVerify.verify_result, mPactVerify.verify_info))
                raise AssertionError(err_msg) from e

            # 执行断言
            for case_validate in case_data.get('validate', []):
                logger.info('断言期望相关参数：check：{},comparator：{},expect：{}'.format(
                    case_validate['check'], case_validate['comparator'], case_validate['expect']))
                comparatorsTest.comparators_Assert(api_response, case_validate['check'],
                                                   case_validate['comparator'], case_validate['expect'])
                logger.info('测试用例断言成功')

        except Exception as e:
            logger.exception('测试用例请求失败，原因：{}'.format(e))
            raise AssertionError("请求失败") from e
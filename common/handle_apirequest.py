# from symbol import return_stmt
import ast
import allure
import logging

import ast

code = """
def example():
    return 42
"""
tree = ast.parse(code)
for node in ast.walk(tree):
    if isinstance(node, ast.Return):
        print("Found a RETURN statement")

# 假设 logger 和 baseRequest 已经定义和初始化
logger = logging.getLogger(__name__)
class BaseRequest: # 假设的类，用于模拟 baseRequest 的行为
    def run_main(self, method, url, params, headers):
      # 这里应该实现实际的请求逻辑
      # 返回一个模拟的响应对象
      import requests
      class MockRequest:
          def json(self):
              return {"status": "success",
                      "data": "mock data"
                      }
              return MockRequest()
baseRequest = BaseRequest

class ApiRequest:
      def api_request(self, base_url, test_case_data, case_data):
          get_name = None
          get_url = None
          get_method = None
          get_headers = None
          get_cookies = None
          get_case_name = None
          get_case_params = None
          response_data = None

          try:
             get_name = test_case_data['config']['name']
             get_url = base_url + test_case_data['config']['url']
             get_method = test_case_data['config']['method']
             get_headers = test_case_data['config']['headers']
             get_cookies = test_case_data['config']['cookies']

          except Exception as e:
             logger.exception('获取用例基本信息失败，{}'.format(e))

          try:
             get_case_name = case_data['name']
             get_case_params = case_data['params']
          except Exception as e:
             logger.exception('获取测试用例信息失败，{}'.format(e))
          with allure.step("请求接口：%s,请求地址：%s,请求方法：%s,请求头：%s,请求Cookies：%s" % (
                 get_name, get_url, get_method, get_headers, get_cookies)):
             allure.attach("接口用例描述：", "{0}".format(get_case_name))
             allure.attach("接口用例请求参数：", "{0}".format(get_case_params))
          logger.info(
             '请求接口名：%r，请求地址：%r，请求方法：%r，请求头：%r，请求Cookies：%r' % (get_name, get_url, get_method, get_headers, get_cookies))
          logger.info('请求接口名：%r，请求接口用例名：%r，接口用例请求参数：%r' % (get_name, get_case_name, get_case_params))
          try:
             response_data = baseRequest.run_main(get_method, get_url, get_case_params, get_headers)
          except Exception as e:
             logger.exception('用例请求返回失败，{}'.format(e))
             return None # 或者返回一个错误响应对象
          try:
              response_json = response_data.json
          except AttributeError:
              logger.error('响应对象没有 json 方法')
              response_json = {}  # 或者其他默认值
          logger.info('请求接口名：%r，请求接口用例名：%r，返回参数：%r' % (get_name, get_case_name, response_data.json))
          return response_data
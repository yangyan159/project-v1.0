
# import requests
# from config.config import Config  # 假设 Config 包含 BASE_URL, DEFAULT_HEADERS, TIMEOUT 等配置
#
# class RequestUtils:
#     def __init__(self, base_url=None, headers=None, timeout=None):
#         """
#         初始化 RequestUtils 实例
#         :param base_url: 基础 URL，可选，默认为 Config 中的 BASE_URL
#         :param headers: 默认请求头，可选，默认为 Config 中的 DEFAULT_HEADERS
#         :param timeout: 请求超时时间，可选，默认为 Config 中的 TIMEOUT
#         """
#         self.base_url = base_url or Config.BASE_URL
#         self.headers = headers or Config.DEFAULT_HEADERS
#         self.timeout = timeout or Config.TIMEOUT
#
#     def _build_url(self, endpoint):
#         """
#         构建完整的请求 URL
#         :param endpoint: 请求的路径
#         :return: 完整的 URL
#         """
#         return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
#
#     def get(self, url, headers=None, **kwargs):
#         """
#         发送 GET 请求
#         :param url: 请求路径
#         :param headers: 可选的请求头，会覆盖默认请求头
#         :param kwargs: 其他 requests.get 的参数
#         :return: 响应对象
#         """
#         try:
#             full_url = self._build_url(url)
#             response = requests.get(full_url, headers=headers or self.headers, timeout=self.timeout, **kwargs)
#             response.raise_for_status()  # 检查 HTTP 状态码，抛出异常如果非 2xx
#             return response
#         except requests.RequestException as e:
#             # 可以根据需要记录日志或抛出自定义异常
#             print(f"GET 请求失败: {e}")
#             raise
#
#     class RequestUtils:
#         @staticmethod
#         def get(url, **kwargs):
#             return requests.get(url, **kwargs)
#
#         # class RequestUtils:
#         #     @staticmethod
#         #     def post(url, json=None, headers=None):
#         #         import requests
#         #         return requests.post(url, json=json, headers=headers)
#
#         @staticmethod
#         def post(url, **kwargs):
#             return requests.post(url, **kwargs)
#
#     @staticmethod
#     def post(url, json=None, headers=None):
#         import requests
#         return requests.post(url, json=json, headers=headers)
#     def post(self, url, json=None, headers=None, **kwargs):
#         """
#         发送 POST 请求
#         :param url: 请求路径
#         :param json: 请求体数据
#         :param headers: 可选的请求头，会覆盖默认请求头
#         :param kwargs: 其他 requests.post 的参数
#         :return: 响应对象
#         """
#         try:
#             full_url = self._build_url(url)
#             response = requests.post(full_url, json=json, headers=headers or self.headers, timeout=self.timeout, **kwargs)
#             response.raise_for_status()  # 检查 HTTP 状态码，抛出异常如果非 2xx
#             return response
#         except requests.RequestException as e:
#             # 可以根据需要记录日志或抛出自定义异常
#             print(f"POST 请求失败: {e}")
#             raise

        # # base/request_utils.py
        # import requests
        #
        # class RequestUtils:
        #     @staticmethod
        #     def post(url, json=None, headers=None):
        #         return requests.post(url, json=json, headers=headers)


import requests
from config.config import Config  # 假设 Config 包含 BASE_URL, DEFAULT_HEADERS, TIMEOUT 等配置

class RequestUtils:
    def __init__(self, base_url=None, headers=None, timeout=None):
        """
        初始化 RequestUtils 实例
        :param base_url: 基础 URL，可选，默认为 Config 中的 BASE_URL
        :param headers: 默认请求头，可选，默认为 Config 中的 DEFAULT_HEADERS
        :param timeout: 请求超时时间，可选，默认为 Config 中的 TIMEOUT
        """
        self.base_url = base_url or Config.BASE_URL
        self.headers = headers or Config.DEFAULT_HEADERS
        self.timeout = timeout or Config.TIMEOUT

    def _build_url(self, endpoint):
        """
        构建完整的请求 URL
        :param endpoint: 请求的路径
        :return: 完整的 URL
        """
        return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"

    def get(self, endpoint, headers=None, **kwargs):
        """
        发送 GET 请求
        :param endpoint: 请求的路径
        :param headers: 可选的请求头，会覆盖默认请求头
        :param kwargs: 其他 requests.get 的参数
        :return: 响应对象
        """
        try:
            full_url = self._build_url(endpoint)
            response = requests.get(full_url, headers=headers or self.headers, timeout=self.timeout, **kwargs)
            response.raise_for_status()  # 检查 HTTP 状态码，抛出异常如果非 2xx
            return response
        except requests.RequestException as e:
            # 可以根据需要记录日志或抛出自定义异常
            print(f"GET 请求失败: {e}")
            raise

    def post(self, endpoint, json=None, headers=None, **kwargs):
        """
        发送 POST 请求
        :param endpoint: 请求的路径
        :param json: 请求体数据
        :param headers: 可选的请求头，会覆盖默认请求头
        :param kwargs: 其他 requests.post 的参数
        :return: 响应对象
        """
        try:
            full_url = self._build_url(endpoint)
            response = requests.post(full_url, json=json, headers=headers or self.headers, timeout=self.timeout, **kwargs)
            response.raise_for_status()  # 检查 HTTP 状态码，抛出异常如果非 2xx
            return response
        except requests.RequestException as e:
            # 可以根据需要记录日志或抛出自定义异常
            print(f"POST 请求失败: {e}")
            raise
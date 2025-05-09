
import requests

class apiRequest:
    @staticmethod
    def api_request(url, method="GET", **kwargs):
        try:
            response = requests.request(method, url, **kwargs)
            return response
        except Exception as e:
            raise RuntimeError(f"API 请求失败: {e}")
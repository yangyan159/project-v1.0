
import requests
import custom_logging

# 配置日志记录器
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

class BaseRequest:

    def send_get(self, url, data, header=None, cookie=None):
        """
        Requests发送GET请求
        :param url: 请求地址
        :param data: GET请求参数
        :param cookie: cookie参数
        :param header: header参数
        """
        response = requests.get(url=url, params=data, cookies=cookie, headers=header)
        return response

    def send_post(self, url, data, header=None, cookie=None):
        """
        Requests发送POST请求
        :param url: 请求地址
        :param data: POST请求参数
        :param cookie: cookie参数
        :param header: header参数
        """
        response = requests.post(url=url, json=data, cookies=cookie, headers=header)
        return response

    def run_main(self, method, url, data, header, cookie=None):
        """
        主函数调用，根据请求方法执行GET或POST请求
        :param method: 请求方法（'GET' 或 'POST'）
        :param url: 请求地址
        :param data: 请求参数
        :param header: header参数
        :param cookie: cookie参数
        """
        try:
            result = ''
            if method.upper() == 'GET':
                result = self.send_get(url, data, header, cookie)
            elif method.upper() == 'POST':
                result = self.send_post(url, data, header, cookie)
            return result
        except Exception as e:
            logger.exception('请求主函数调用失败：{}'.format(e))

# 示例用法
if __name__ == "__main__":
    request_handler = BaseRequest()
    # 示例请求
    response = request_handler.run_main('GET', 'https://api-uat.mos.csvw.com', {'key': 'value'}, {'Authorization': 'Bearer token'})
    print(response.status_code, response.text)
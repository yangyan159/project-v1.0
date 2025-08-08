

import requests
import threading
import time
import random
import string
from concurrent.futures import ThreadPoolExecutor
from requests.exceptions import JSONDecodeError  # 添加缺失的导入

class LoadTester:
    def __init__(self):
        # 基础配置
        self.BASE_URL = "https://api-uat.mos.csvw.com"
        self.ENDPOINT = "/mos/operation/home/api/v2/app/brand/homePage/page"
        self.CONCURRENT_USERS = 20      # 并发用户数
        self.TOTAL_REQUESTS = 20      # 总请求数
        self.TIMEOUT = 30               # 超时时间(秒)

        # 统计变量
        self.success_count = 0
        self.failure_count = 0
        self.total_response_time = 0
        self.lock = threading.Lock()

        # 请求模板
        self.headers = {
            "deviceId": "F5A5DE5A8D484C8ABB876E74DD953A31",
            "Accept-Language": "zh",
            "Content-Type": "application/json; charset=utf-8",
            "Timestamp": "1742534811361",
            "X-Tingyun": "c=A|qML6HB1SfvI;u=RjVBNURFNUE4RDQ4NEM4QUJCODc2RTc0REQ5NTNBMzE=",
            "Connection": "keep-alive",
            "TraceId": "F5A5DE5A8D484C8ABB876E74DD953A31_sc_VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1_1742534811361",
            "Accept": "application/json",
            "Authorization": "",
            "OS": "iOS",
            "Nonce": "DD60A80C7BAE4EC49DD8FB51A37CB9DD",
            "Did": "VW_APP_iPhone_ea237a7b87e7403b9f944d17a454fcee_15.4_4.0.1"
        }

    def generate_random_data(self):
        """生成随机测试数据"""
        mobile = "133" + "".join(random.choices(string.digits, k=8))
        device_id = f"VW_APP_iPhone_{''.join(random.choices(string.ascii_lowercase + string.digits, k=32))}"
        return {
            "picContent": "",
            "deviceId": device_id,
            "mobile": mobile,
            "brand": "vw",
            "deviceType": random.choice(["ios", "android"]),
            "scope": "openid",
            "pwd": "Abc123456",
            "picTicket": ""
        }

    def send_request(self):
        """发送单个请求"""
        try:
            start_time = time.time()
            payload = self.generate_random_data()

            body = {
                "pageIndex": 1,
                "channel": "app",
                "brand": "VW",
                "pageSize": 10,
                "categoryType": "activity,recommend,drive,homeCard",
                "terminalType": random.choice(["ios", "android"])
            }
            url = f"{self.BASE_URL}{self.ENDPOINT}"
            print(f"Sending request to: {url}")
            print(f"Sending request with payload: {body}")

            response = requests.post(
                url,
                json=body,
                headers=self.headers,
                timeout=self.TIMEOUT,
                verify=False  # 仅测试环境使用
            )
            elapsed = (time.time() - start_time) * 1000
            print(f"Response status: {response.status_code}")
            print(f"Response time: {elapsed} ms")
            print(f"Response body: {response.text}")
            # 状态码判断逻辑
            # if 200 <= response.status_code < 300:  # 检查2xx成功状态码
            #     try:
            #         if response.json().get("code") == 000000:
            #             with self.lock:
            #                 self.success_count += 1
            #                 self.total_response_time += elapsed
            #     except JSONDecodeError:
            #         with self.lock:
            #             self.failure_count += 1
            # else:
            #     with self.lock:
            #         self.failure_count += 1
            #         print(f"HTTP Error: {response.status_code} - {response.text}")

            if response.status_code == 200 and response.json().get("code") == '000000':
                with self.lock:
                    self.success_count += 1
            else:
                with self.lock:
                    self.failure_count += 1
                    with self.lock:
                        self.total_response_time += elapsed

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {type(e).__name__} - {str(e)}")
            with self.lock:
                self.failure_count += 1
        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            with self.lock:
                self.failure_count += 1

    def run_test(self):
        """执行压力测试"""
        try:
            start_time = time.time()

            with ThreadPoolExecutor(max_workers=self.CONCURRENT_USERS) as executor:
                futures = [executor.submit(self.send_request) for _ in range(self.TOTAL_REQUESTS)]

                completed = 0
                for future in futures:
                    try:
                        future.result(timeout=self.TIMEOUT + 2)
                        with self.lock:
                            completed += 1
                            print(f"Completed: {completed}/{self.TOTAL_REQUESTS}")
                    except Exception as e:
                        print(f"Future failed: {str(e)}")
                        with self.lock:
                            self.failure_count += 1

            # 等待所有线程完成
            while threading.active_count() > 1:
                time.sleep(0.1)

            total_duration = time.time() - start_time
            success_rate = round(self.success_count / self.TOTAL_REQUESTS * 100, 2) if self.TOTAL_REQUESTS > 0 else 0
            avg_response_time = round(self.total_response_time / self.success_count, 2) if self.success_count > 0 else 0
            qps = round(self.TOTAL_REQUESTS / total_duration, 2) if total_duration > 0 else 0

            print("\n=== 压力测试报告 ===")
            print(f"目标接口: {self.BASE_URL}{self.ENDPOINT}")
            print(f"并发用户数: {self.CONCURRENT_USERS}")
            print(f"总请求数: {self.TOTAL_REQUESTS}")
            print(f"成功请求: {self.success_count}")
            print(f"失败请求: {self.failure_count}")
            print(f"成功率: {success_rate}%")
            print(f"平均响应时间: {avg_response_time}ms")
            print(f"总耗时: {round(total_duration, 2)}秒")
            print(f"QPS: {qps}")

        except Exception as e:
            print(f"Error in run_test: {str(e)}")

if __name__ == "__main__":
    tester = LoadTester()
    tester.run_test()






import requests
import json
import pytest
# import random
from collections.abc import Mapping
import collections.abc
collections.Mapping = collections.abc.Mapping


class TestExample:
    BASE_URL = "https://api-uat.mos.csvw.com"

    def test_post_example(self):

        headers= {
        "Accept": "application/json",
        "X-Tingyun": "c=A|qML6HB1SfvI;u=RERDMDJERDFENkVCNDJFMUJFQjVERkFBRDg3OTUxQ0M=",
        "Did": "VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1",
        "Connection": "keep-alive",
        "deviceId": "DDC02DD1D6EB42E1BEB5DFAAD87951CC",
        "Timestamp": "1741935384453",
        "Content-Type": "application/json; charset=utf-8",
        "Accept-Language": "zh",
        "Nonce": "0B0AB6FEC31748E09428D5552C406CEA",
        "OS": "iOS",
        "TraceId": "AC1B8A2D-D2C4-4E67-9F6D-142E92233096_sc_VW_APP_iPhone_1298b76453404aac8e8fab0f5a721b5f_17.4.1_4.0.1_1741935384453",
            'Authorization': 'Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjE2OTQ3MWZjLWZkNDYtNDdjMC1hNzE3LWJlMjI4ODAyNmQ1NyIsImhvcyI6IlZXIiwicm9sIjoiUFJJTUFSWV9VU0VSIiwic3R5cCI6IlQzIiwiYXVkIjoid3d3LnN2dy5jb20uY24iLCJ2aW4iOiJMU1ZVSjZCMjZNTjAxMDg5MyIsInRudCI6InZ3IiwiZXhwIjoxNzQ0Mjk0OTkzLCJpYXQiOjE3NDQyNTE3OTMsInJ0LWlkIjoiOThkNjgyMzYtODFhZi00N2M4LWE5OTgtZWUxNDcyNGI3OWIzIiwibGNzIjpbXSwianRpIjoiOTk4MWY1MTctOThmMy00MDI3LWE4NDUtODFjY2UzODc1OTk5In0.GcNbFqwRRfrdysr3pSCe-QD_gUdlPee2eoRkDMOzTho_yKRR3KMy9h1lIncHeA5Cqcpul5l06embpqZkHYoxww'
        }
        def assert_api_response(self,response,expected_code="000000"):
            """公共断言方法"""
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            try:
                response_data = response.json()
            except json.JSONDecodeError as e:
                pytest.fail(f"Invalid JSON response: {e.msg}")

            assert response_data.get('code') == expected_code, (
                f"Expected code {expected_code}, got {response_data.get('code', 'N/A')}"
            )
            return response_data
         # 获取商品列表
        full_url2 = f"{self.BASE_URL}/mos/product/api/v1/app/list"
        params = {
            "userId" : "1927291925427142656",
            "vin" : "LSVUJ6B26MN010893"
        }
        print(full_url2)
        response2 = requests.get(full_url2, headers=headers,params=params)
        # AssertUtils.assert_status_code(response2, 200)

        try:
            response_data2 = response2.json()
            print(json.dumps(response_data2, indent=2))  # 打印完整响应数据
        except json.JSONDecodeError:
            pytest.fail("Response 2 is not a valid JSON")

        print(response2.json())
        print("接口2测试通过:pass")

        # assert response2.status_code == 200, f"Expected status code 200, but got {response2.status_code}"
        assert response_data2.get('code') == '000000', "响应体中的'code'字段不是'000000'"

        print(json.dumps(response_data2, indent=2))
        # 从响应数据中获取商品分类列表（若不存在则返回空字典再取空列表）
        goods_categories = response_data2.get('data', {}).get('goodsCategories', [])
        # 确保分类存在
        target_category = next((cat for cat in goods_categories if cat.get("category") == 'wifi_flow'), None)
        # 初始化商品列表
        goods_list = []  # 默认值设为空列表
        if not target_category:
            pytest.fail("未找到目标商品分类 (category=wifi_flow)")
        else:
            # 只有找到分类时才获取商品列表
            goods_list = target_category.get("goods", [])
            if not goods_list:
                pytest.fail("目标分类下无商品列表")
        #     # 正确获取商品列表
        #     goods_list = target_category.get("goods", [])
        #     if not goods_list:
        #         pytest.fail("目标分类下无商品列表")
        # available_index = min(3, len(goods_list) - 1) if goods_list else 0
        # first_goods = goods_list[available_index]
        # 确保目标分类存在且包含商品列表
        if target_category and (goods_list := target_category.get("goods", [])):
            # 检查列表长度是否足够获取第2个商品（索引1）
          if len(goods_list) >= 2:
            # second_goods = goods_list[1]  # 获取第3个商品（索引2）
            # pytest.fail(f"预期至少有4个商品，实际只有{len(goods_list)}个")
            second_goods = goods_list[1]
            second_goods_id = second_goods.get("goodsId")  # 提取goodsId
            print(f"第2个商品的goodsId是: {second_goods_id}")
          else:
            pytest.fail("商品列表不足2个，无法获取第2个商品")
        else:
              pytest.fail("未找到目标分类或商品列表为空")

#             if goods_id is not None:
#                 print(f"第三个商品的goodsId是: {goods_id}")
#     else:
#                 print("第三个商品缺少goodsId字段")
# else:
#             print("商品列表不足3个，无法获取第三个商品")
        # 现在 goods_list 已正确定义，可以安全使用
        # available_index = min(3, len(goods_list) - 1) if goods_list else 0
        # first_goods = goods_list[available_index]
        # # 查找目标分类（示例使用 wifi_flow）
        # target_category = next((cat for cat in goods_categories if cat.get("category") == 'wifi_flow'), None)
        #
        #
        # if not target_category:
        #     pytest.fail("未找到目标商品分类 (category=wifi_flow)")
        #
        # goods_list = target_category.get("goods", [])
        # if not goods_list:
        #     pytest.fail("目标分类下无商品列表")
        # # 取第一个商品
        # first_goods = goods_list[0]
        # goodsId = first_goods.get("goodsId")

        # 最终断言
        # assert goodsId is not None, "未找到有效的 goodsId"

        # 发送获取流量详情请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url3 = f"{self.BASE_URL}/mos/product/api/v1/app/getFlowInfo/remain/unionData"
        params = {
            "brand" : "VW",
            "userId" : "1927291925427142656",
            "vin" : "LSVUJ6B26MN010893"
        }
        response3 = requests.get(full_url3, headers=headers,params=params)
        try:
            response_data3 = response3.json()
            print(json.dumps(response_data3, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 3 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url3)
        print(response3)
        print("接口3测试通过:pass")
        assert response3.status_code == 200, "第三个接口的状态码不是200"
        assert response_data3.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"

        # 发送获取商品详情请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url4 = f"{self.BASE_URL}/mos/product/api/v1/app/getGoodsDetail"
        params = {
            "brand": "VW",
            "goodsId" : second_goods_id,
            # "goodsId" : "2250455765585158144",
            "vin" : "LSVUJ6B26MN010893"
        }
        response4 = requests.get(full_url4, headers=headers,params=params)
        try:
            response_data4 = response4.json()
            print(json.dumps(response_data4, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 4 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url4)
        print(response4)
        print("接口4测试通过:pass")

        print(f"接口3响应: {response3.text}")  # 打印原始响应
        response_data3 = response3.json()
        print(json.dumps(response_data3, indent=2))  # 格式化打印

        assert response4.status_code == 200, "第三个接口的状态码不是200"
        assert response_data4.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"
        #
        # 发送创建商品订单请求
        BASE_URL = "https://api-uat.mos.csvw.com"
        full_url5 = f"{self.BASE_URL}/mos/order/api/v1/app/goodsOrder/create"
        payload = {
            "quantity": 1,
            "deviceId": "F5A5DE5A8D484C8ABB876E74DD953A31",
            "brand": "VW",
            "vin": "LSVUJ6B26MN010893",
            "goodsId": second_goods_id,
            "userId": "1927291925427142656"
        }
        response5 = requests.post(full_url5, headers=headers,json=payload)
        try:
            response_data5 = response5.json()
            print(json.dumps(response_data5, indent=2))
        except json.JSONDecodeError:
            pytest.fail("Response 5 is not a valid JSON")
        # requests.assert_status_code(response3, 200)
        print(full_url5)
        print(response5)
        print("接口5测试通过:pass")
        assert response5.status_code == 200, "第三个接口的状态码不是200"
        assert response_data5.get('code') == '000000', "第三个接口的响应体中的'code'字段不是'000000'"





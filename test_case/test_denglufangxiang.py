

import unittest
from common.login_demo_api import login
from common.basic_utils import read_yaml, get_file_path
import allure
import os

@allure.epic("vshop")
@allure.story("登录")
class TestLogin(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        # 直接设置路径
        yaml_path = r'D:\自动化 - 副本\test_data\login.yaml'
        # 读取 YAML 文件
        result = read_yaml(yaml_path)
        print("YAML content:", result)  # 打印读取的内容
        # 假设 YAML 文件中有一个 'login' 键，存储登录数据
        cls.login_data = result.get('login')
        print("Login data:", cls.login_data)  # 打印登录数据

    # # case1 : 测试登录成功
    # @allure.title("输入正确的用户名和正确的密码进行登录")
    # @allure.description("预期结果:登录成功")
    # def test_login_success(self):
    #     res = self.login_data[0]    # 获取列表中第一个值
    #     login_result = login(res.get('mobile'),res.get("pwd"))
    #     # 验证响应状态码
    #     self.assertEqual(login_result.get('code'), '000000')
    #     # 验证data中包含idToken
    #     self.assertIn('idToken', login_result['data'])
    #     # 验证description
    #     self.assertEqual(login_result.get('description'), 'success')

    # case2 : 测试密码错误
    @allure.title("输入正确的用户名和错误的密码进行登录")
    @allure.description("预期结果:用户帐号或密码不正确")
    def test_password_is_wrong(self):
        res = self.login_data[1]    # 获取列表中第二个值
        login_result = login(res.get('mobile'),res.get("pwd"))
        self.assertEqual(login_result.get('code'), '1001')
        # 验证data中包含success
        self.assertEqual(login_result.get('description'), '用户帐号或密码不正确')

    # # case3 : 测试密码为空
    # @allure.title("输入正确的用户名和空的密码进行登录")
    # @allure.description("预期结果:参数不对")
    # def test_password_is_null(self):
    #     res = self.login_data[2]    # 获取列表中第三个值
    #     login_result = login(res.get('username'),res.get("password"))
    #     self.assertEqual(res.get("code"), login_result.get('errno'))
    #     self.assertEqual(res.get("message"), login_result.get('errmsg'))
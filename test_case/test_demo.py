


import pytest
import config,excel_data,base # 确保这些模块或类可以被正确导入
import base.api_requests
class TestClass:
    """用例编写模板"""
    @classmethod
    def setup_class(cls): # 初始化配置和测试用例数据
        cls.config = config('config', 'config.yml').read_data()  # 获取config配置文件
        cls.excel_data = excel_data('test_file', 'demo.xlsx').get_excel_data()  # # 获取用例数据

   # 获取yaml测试用例
    yaml_data = config('config','config.yml').read_data()

    @classmethod
    def teardown_class(cls): # 清理资源（如果需要）

        pass

    def setup_class(cls):
        """编写类启动函数"""
        pass

    def teardown_class(cls):
        """编写类关闭函数"""
        pass

    @pytest.mark.smoke
    @pytest.mark.parametrize("data", ["excel_data"])  # 注意这里应该是cls.excel_data，但直接传递变量需要调整parametrize的使用方式
    def test_case(self,data):  # 测试逻辑

        """编写测试用例"""
        print("用例id: " + str(data[0]))
        print("用例名称: " + str(data[2]))
        print("请求方式: " + str(data[3]))
        print("请求地址: " + str(data[4]))
        print("预期结果: " + str(data[-2]))
        response = base.api_requests.send_request(method=data[3], url=data[4])
        print(response.status_code)
        assert base.assert_compare(code=int(response.status_code), expected=int(data[-2]))  # 假设assert_compare是正确的方法名，且接受两个参数

if __name__ == '__main__':
    pytest.main(["-s","-v"])



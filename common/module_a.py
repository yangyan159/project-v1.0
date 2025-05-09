
# from module_b import some_function
#
# def function_a():
#     some_function()


# 不在模块级别导入 PactVerify，而是在需要时导入
class A:
    def use_b(self):
        # 假设 B 的某些功能不直接依赖于 A 的实现细节
        pass

    def use_pact_verify(self):
        from common_utils import PactVerify  # 延迟导入
        pact_verify = PactVerify()
        pact_verify.verify()
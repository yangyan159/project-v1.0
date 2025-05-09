
import pandas as pd

# 读取Excel文件
file_path = 'D:/自动化/test_data/testcases.xlsx'
df = pd.read_excel(file_path)   # 加载数据到DataFrame



# 定义一个简单的函数来执行测试用例
def execute_test_case(input_expr, expected_output):
    try:
        # 计算输入表达式的值
        actual_output = eval(input_expr)
        # 检查实际输出是否与预期输出匹配
        if actual_output == expected_output:
            return 'Success'
        else:
            return f'Failure: Expected {expected_output}, but got {actual_output}'
    except Exception as e:
        # 如果发生任何异常，返回错误信息
        return f'Error: {str(e)}'

# 遍历DataFrame中的每一行（每个测试用例）
for index, row in df.iterrows():
    test_case = row['Test Case']
    input_expr = row['Input']
    expected_output = row['Expected Output']

    # 执行测试用例并打印结果
    result = execute_test_case(input_expr, expected_output)
    print(f'Test Case {test_case}: {result}')
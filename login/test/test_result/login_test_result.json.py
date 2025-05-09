

import os
import json

# 指定文件的完整路径
json_file_path = "/自动化/login_test_result.json"  # 替换为您的文件路径

# 检查文件是否存在
if not os.path.exists(json_file_path):
    print(f"错误：{json_file_path} 文件不存在。")
else:
    try:
        with open(json_file_path, "r") as f:
            test_result = json.load(f)
        # 在这里处理 test_result ...
    except json.JSONDecodeError as e:
        print(f"错误：无法解析 {json_file_path} 文件。JSON解码错误：{e}")
    except Exception as e:
        print(f"错误：读取 {json_file_path} 文件时发生错误：{e}")
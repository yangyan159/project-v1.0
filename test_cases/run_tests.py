


# run_tests.py
import pytest

if __name__ == "__main__":
    pytest.main([
        "-v",  # 详细输出
        "--html=report.html",  # 生成HTML报告
        "--self-contained-html",  # 生成独立的HTML文件
        "./tests"  # 测试目录
    ])
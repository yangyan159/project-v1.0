

# base/utils.py

from .report_generator import generate_report  # 使用相对导入

def some_utility_function():
    report = generate_report()
    print(f"Utility function received report: {report}")
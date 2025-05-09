

import subprocess
import os

def run_tests_and_generate_allure_report():
    # 定义结果目录和报告目录
    results_dir = "../results"
    report_dir = "./report"

    # 如果结果目录或报告目录存在，先清理
    if os.path.exists(results_dir):
        subprocess.run(["rmdir", "/s", "/q", results_dir], shell=True)  # Windows 用户
    if os.path.exists(report_dir):
        subprocess.run(["rmdir", "/s", "/q", report_dir], shell=True)

    # 创建结果目录
    os.makedirs(results_dir, exist_ok=True)

    try:
        # 打印 pytest 命令，方便调试
        print("Running pytest command:")
        print(f"pytest --alluredir={results_dir}")

        # 运行 pytest 并生成 Allure 结果
        subprocess.run(["pytest", "--alluredir", results_dir], check=True)

        # 生成 Allure 静态报告
        print("Generating Allure static report...")
        subprocess.run(["allure", "generate", results_dir, "-o", report_dir, "--clean"], check=True)

        print(f"Allure report generated successfully at: {os.path.abspath(report_dir)}")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_tests_and_generate_allure_report()
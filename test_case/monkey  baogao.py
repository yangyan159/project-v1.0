

import pytest
import allure
import subprocess
import logging
import datetime

def configure_logging():
    """配置日志记录，将日志输出到一个包含当前时间戳的文件中，并设置日志级别为 INFO。"""
    log_filename = f"monkey_test_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logging.info("Logging configured. Log file: %s", log_filename)

@pytest.fixture
def setup():
    """测试前的准备工作"""
    configure_logging()
    logging.info("Setup fixture executed.")

@allure.feature("Android Monkey Testing")
@allure.story("Basic Monkey Test")
def test_monkey_basic(setup):
    """
    运行基本的 Monkey 测试。
    """
    package_name = "com.svw.sc.mos"
    throttle = 3
    event_count = 5000

    try:
        # 构建 Monkey 命令
        command = [
            "adb", "shell", "monkey",
            "-p", package_name,
            "-v",
            "--throttle", str(throttle),
            str(event_count)
        ]

        # 运行 Monkey 命令并捕获输出
        with allure.step("Executing Monkey test"):
            result = subprocess.run(command, capture_output=True, text=True, check=True)

        # 输出 Monkey 测试结果
        with allure.step("Logging Monkey test output"):
            logging.info("Monkey test output:")
            logging.info(result.stdout)
            allure.attach(result.stdout, name="Monkey Test Output", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Monkey test completed successfully"):
            logging.info("Monkey test completed successfully.")

    except subprocess.CalledProcessError as e:
        # 如果 Monkey 测试失败，记录错误信息
        with allure.step("Monkey test failed"):
            logging.error("Monkey test failed with error:")
            logging.error(e.stderr)
            allure.attach(e.stderr, name="Monkey Test Error", attachment_type=allure.attachment_type.TEXT)
        pytest.fail("Monkey test failed")

if __name__ == "__main__":
    pytest.main(["--alluredir=./results"])
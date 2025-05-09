import pytest
import allure
import subprocess
import logging
import datetime

def configure_logging():
    """配置日志记录，将日志输出到一个包含当前时间戳的文件中，并设置日志级别为 INFO。"""
    log_filename = f"test_log_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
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

@allure.feature("Example Feature")
@allure.story("Basic Test Example")
def test_example(setup):
    """
    一个简单的测试示例。
    """
    try:
        with allure.step("Step 1: Execute some command"):
            # 使用 shell=True 或通过 cmd.exe 显式调用
            result = subprocess.run(["echo", "Hello, Allure!"], shell=True, capture_output=True, text=True, check=True)
            logging.info("Command output: %s", result.stdout)
            allure.attach(result.stdout, name="Command Output", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Step 2: Assert something"):
            # 这里进行一些断言，例如检查某个条件是否为真
            assert True, "This should always pass"

        with allure.step("Step 3: Finish test"):
            logging.info("Test completed successfully.")

    except Exception as e:
        with allure.step("Test failed"):
            logging.error("Test failed with error: %s", str(e))
            allure.attach(str(e), name="Error Details", attachment_type=allure.attachment_type.TEXT)
        pytest.fail("Test failed")

if __name__ == "__main__":
    pytest.main(["--alluredir=./results"])
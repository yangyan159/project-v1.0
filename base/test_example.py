

import pytest
from logger_helper import get_logger

logger = get_logger(__name__)

def test_example_function():
    logger.info("This is an info message.")
    logger.debug("This is a debug message.")
    # 这里可以添加你的测试逻辑
    assert 1 == 1  # 示例断言

if __name__ == "__main__":
    pytest.main()
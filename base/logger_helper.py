
import custom_logging
import os

def get_logger(name=None):
    """
    获取一个日志记录器实例。

    :param name: 日志记录器的名称，默认为 None（使用根记录器）。
    :return: 日志记录器实例。
    """
    logger = my_logging.getLogger(name)
    logger.setLevel(my_logging.DEBUG)  # 设置日志级别

    # 避免重复添加处理器
    if not logger.handlers:
        # 创建控制台处理器并设置级别为 DEBUG
        ch = my_logging.StreamHandler()
        ch.setLevel(my_logging.DEBUG)

        # 创建格式化器并将其添加到处理器
        formatter = my_logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        ch.setFormatter(formatter)

        # 将处理器添加到日志记录器
        logger.addHandler(ch)

    return logger

# 可选：如果你想从文件配置日志，可以取消注释以下代码，并使用 logging.config.fileConfig()
# import logging.config
# logging.config.fileConfig('logging.conf')
# logger = logging.getLogger(__name__)  # 然后直接使用这个 logger


# import logging
#
# class CustomLogger:
#     def __init__(self, logger_name, log_file=None, log_level=logging.DEBUG):
#         """
#         初始化自定义日志记录器。
#
#         参数:
#         logger_name (str): 日志记录器的名称。
#         log_file (str, optional): 日志文件的路径。默认为None，表示将日志输出到控制台。
#         log_level (int, optional): 日志级别。默认为logging.DEBUG。
#         """
#         self.logger = logging.getLogger(logger_name)
#         self.logger.setLevel(log_level)
#
#         # 创建一个控制台处理器，并设置级别为DEBUG
#         console_handler = logging.StreamHandler()
#         console_handler.setLevel(log_level)
#
#         # 创建一个格式化器并将其添加到控制台处理器
#         formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#         console_handler.setFormatter(formatter)
#
#         # 将控制台处理器添加到日志记录器
#         self.logger.addHandler(console_handler)
#
#         # 如果提供了日志文件路径，则创建一个文件处理器
#         if log_file:
#             file_handler = logging.FileHandler(log_file)
#             file_handler.setLevel(log_level)
#             file_handler.setFormatter(formatter)
#             self.logger.addHandler(file_handler)
#
#     def debug(self, message):
#         """记录DEBUG级别的日志。"""
#         self.logger.debug(message)
#
#     def info(self, message):
#         """记录INFO级别的日志。"""
#         self.logger.info(message)
#
#     def warning(self, message):
#         """记录WARNING级别的日志。"""
#         self.logger.warning(message)
#
#     def error(self, message):
#         """记录ERROR级别的日志。"""
#         self.logger.error(message)
#
#     def critical(self, message):
#         """记录CRITICAL级别的日志。"""
#         self.logger.critical(message)
#
# # 示例用法
# if __name__ == "__main__":
#     logger = CustomLogger('my_logger', log_file='my_log.log')
#     logger.info('This is an info message.')
#     logger.warning('This is a warning message.')
#     logger.error('This is an error message.')


import logging
import time
import os
from logging.handlers import RotatingFileHandler


def filePath(directory):
    """
    根据目录名返回完整的文件路径。
    此函数应实现为返回实际文件路径的逻辑。
    例如，可以返回当前工作目录下的指定子目录路径。
    """
    # 假设返回当前目录下的指定子目录路径
    return os.path.join(os.getcwd(), directory)


class Logger(object):
    def __init__(self, logger_name='my_logger', level='info'):
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(self._get_level(level))

        # 获取日志文件的完整路径和名称
        log_dir = filePath('log')
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        self.logFileName = os.path.join(log_dir, time.strftime("%Y_%m_%d") + f'_{logger_name}.log')

        # 创建文件处理器并设置日志格式
        file_handler = logging.FileHandler(self.logFileName)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)

        # 添加文件处理器到日志记录器
        self.logger.addHandler(file_handler)

        # 可选：设置日志轮转（例如，每天轮转日志）
        # 注意：此示例未实现日志轮转，因为需要更复杂的逻辑来确定何时轮转日志。
        # 若要实现日志轮转，可使用RotatingFileHandler或TimedRotatingFileHandler。

        # 示例：使用TimedRotatingFileHandler每天轮转日志
        # 注意：以下代码已被注释掉，因为在实际应用中，您可能需要根据需要启用和调整它。
        # if self.backupCount > 0:
        #     timed_handler = logging.TimedRotatingFileHandler(self.logFileName, when='midnight', backupCount=self.backupCount)
        #     timed_handler.setFormatter(formatter)
        #     self.logger.addHandler(timed_handler)
        #     # 若使用TimedRotatingFileHandler，则可能需要移除FileHandler以避免日志重复输出
        #     # self.logger.removeHandler(file_handler)  # 根据需要启用此行

    def _get_level(self, level_str):
        """
        根据字符串返回对应的日志级别。
        """
        level_mapping = {
            'debug': logging.DEBUG,
            'info': logging.INFO,
            'warning': logging.WARNING,
            'error': logging.ERROR,
            'critical': logging.CRITICAL
        }
        return level_mapping.get(level_str.lower(), logging.INFO)  # 默认级别为INFO

    def debug(self, message):
        self.logger.debug(message)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def critical(self, message):
        self.logger.critical(message)


# # 示例用法
# if __name__ == "__main__":
#     logger = Logger(logger_name='example_logger', level='debug')
#     logger.info('This is an info message.')
#     logger.warning('This is a warning message.')
#     logger.error('This is an error message.')

# 配置日志记录
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('log.log'),
        logging.StreamHandler()
    ]
)

# 创建一个日志记录器
logger = logging.getLogger('example_logger')
logger.setLevel(logging.DEBUG)

# 创建一个RotatingFileHandler，限制每个日志文件的大小为1MB，保留3个备份
handler = RotatingFileHandler('log.log', maxBytes=1024*1024, backupCount=3)
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))

# 添加处理器
logger.addHandler(handler)
logger.addHandler(logging.StreamHandler())

# 记录不同级别的日志
logger.debug('This is a debug message.')
logger.info('This is an info message.')
logger.warning('This is a warning message.')
logger.error('This is an error message.')
logger.critical('This is a critical message.')
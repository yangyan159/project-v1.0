

# custom_logging.py
import logging

# 配置日志记录
logging.basicConfig(
    level=logging.DEBUG,   # 设置日志级别为DEBUG，显示所有级别的日志
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S,%f',  # 自定义时间格式（精确到毫秒）
    handlers=[
        logging.FileHandler('../base/log.log'),
        logging.StreamHandler() # 输出到控制台
    ]
)

# 创建一个日志记录器
logger = logging.getLogger('example_logger')

# 记录不同级别的日志
def test_api():
    logger.debug('This is a debug message.')
    logger.info('This is an info message.')
    logger.warning('This is a warning message.')
    logger.error('This is an error message.')
    logger.critical('This is a critical message.')

if __name__ == '__main__':
    test_api()
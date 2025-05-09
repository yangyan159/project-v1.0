

import os
import logbook
from logbook import Logger, StreamHandler, TimedRotatingFileHandler
from datetime import datetime

# 假设 BasePath 是全局定义的日志基础路径
BasePath = '/base/base/path'  # 替换为实际路径

# 自定义日志格式化函数
def log_type(record, handler):
     return  "[{date}] [{level}] [{filename}] [{func_name}] [{lineno}] {msg}".format(
          date=record.time.strftime('%Y-%m-%d %H:%M:%S'),  # 日志时间格式化为字符串
          level=record.level_name,  # 日志等级
          filename=os.path.split(record.filename)[-1],  # 文件名
          func_name=record.func_name,  # 函数名
          lineno=record.lineno,  # 行号
          msg=record.message  # 日志内容
     )
     # return log
     # 日志存放路径
     LOG_DIR = os.path.join(BasePath,'/log') # 修正路径拼接方式
     print(LOG_DIR)
     if not os.path.exists(LOG_DIR):
         os.makedirs(LOG_DIR)

         # 脚本日志
         run_log = Logger("global_log")

         def init_logger():
              # 日志打印到屏幕
             log_std = StreamHandler()
             log_std.formatter = log_type  # 设置格式化器

         # 日志打印到文件
     log_file = TimedRotatingFileHandler(
         os.path.join(LOG_DIR, '%s.log' % 'log'),
         date_format='%Y-%m-%d',
         bubble=True,
         encoding='utf-8'
     )
     log_file.formatter = log_type  # 设置格式化器


     # def init_logger():
     logbook.set_datetime_format("local")  # 设置日志时间为本地时间
     run_log.handlers = []    # 清空之前的处理器
     run_log.handlers.append(log_file)    # 添加文件处理器
     run_log.handlers.append(log_std)      # 添加屏幕处理器
         # return ""

         # 示例：初始化日志并记录一条日志
     init_logger()
     run_log.info("This is info message")

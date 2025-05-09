


import configparser
import logging


# 假设BasePath 是一个全局变量需要在其他地方定义
# 这里为了示例，先简单定义一个BasePath
import os
from cgitb import handler

BasePath = os.path.dirname(os.path.abspath(__file__))   # 当前脚本所在目录

# 配置日志
logging.basicConfig(level=logging.INFO)
logging = logging.getLogger(__name__)  # 使用 logger 作为日志对象

class HandleInit:
      # 读取配置文件
      def load_ini(self):
         file_path = os.path.join(BasePath, "config/config.ini") # 使用 os.path.join 拼接路径
         cf = configparser.ConfigParser()
         cf.read(file_path, encoding='UTF-8')
         return cf

      # 获取ini里面对应key的value
      def get_value(self, key, node=None):
          cf = None   # 初始化 cf
          if node is None:   # 使用 `is None` 而不是 `== None`
            cf = self.load_ini()
          else:
              # 如果 node 不为Nome，但这里没有实现逻辑，可能需要根据需求调整
              logger.warning('未实现 node 不为 None 的情况，node: {}'.format(node))
              return  None
              pass

          try:
              if cf is not None:  # 确保 cf 已正确加载
                  if node:
                      data = cf.get(node, key)
                      logger.info('获取配置文件的值，node：{}，key: {}, data: {}'.format(node, key, data))
                  else:
                      # 假设我们想要处理一个“默认”配置（这里仅作示意，configparser 没有直接的默认节）
                      # 你可以通过其他方式（如读取一个默认的配置字典）来实现
                      # 这里仅返回 None 或一个默认值作为示意
                      data = None  # 或者一个默认值，比如 'default_value'
                      logger.info('获取默认配置（假设），key: {}, data: {}'.format(key, data))  # 示意
              else:
                  logger.error('配置文件未加载，无法获取值，node：{}, key：{}'.format(node, key))
                  data = None
          except Exception as e:
              logger.exception('没有获取到对应的值，node: {}, key: {}, 错误信息：{}'.format(node, key, e))
              data = None

          return data  # 确保返回 data

          # 示例方法
          handler_init = HandleInit()
          value = handler_init.get_value('some_key','some_node')
          print(value)
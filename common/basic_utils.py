

import os
import yaml

def get_file_path(file_name):
    """
    获取文件的完整路径
    :param file_name: 文件名（例如：'login.yaml'）
    :return: 文件的完整路径
    """
    # 假设文件位于当前目录的 data 文件夹中
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, 'data', file_name)
    return file_path

def read_yaml(file_path):
    """
    读取 YAML 文件并返回 Python 对象
    :param file_path: YAML 文件的完整路径
    :return: YAML 文件内容的 Python 对象
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"YAML file not found at {file_path}")
    except yaml.YAMLError as e:
        raise yaml.YAMLError(f"Error parsing YAML file: {e}")
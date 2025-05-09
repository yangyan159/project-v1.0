
import json
from cgitb import handler


class HandleJson:
    # 读取json文件
    def load_json(self, file_name):
        if file_name == None:
            print("文件名为空")
            return {}
            file_path = ""
        else:
            file_path = file_name
        try:
            with open(file_path, encoding='UTF-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print(f"未找到json文件或读取失败：{e}")
            return {}

    # 读取json文件里具体的字段值
    def get_json_value(self, key, file_name):
        if file_name == None:
           return ""

        jsonData = self.load_json(file_name)
        if key is None:
            return ""
        # getJsonValue = ""
        else:
            return jsonData.get(key,"")  # 使用 get 方法并提供默认值
          # getJsonValue = jsonData.get(key)
# 示例用法
if __name__ == "__main__":
    handler = HandleJson()
    data = handler.load_json("ceshiyongli.json")
    print(data)
    value = handler.get_json_value("some_key","ceshiyongli.json")
    print(value)


# return getJsonValue

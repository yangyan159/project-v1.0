
import pyautogui
from PIL import Image
import os
import custom_logging

# 配置日志
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


class Screenshot:
    @staticmethod
    def take_screenshot(file_path="screenshot.png"):
        """
        截取当前屏幕并保存到指定路径。

        :param file_path: 截图保存的文件路径，默认为当前目录下的 'screenshot.png'
        """
        try:
            # 使用 pyautogui 截取屏幕
            screenshot = pyautogui.screenshot()

            # 确保文件路径的目录存在
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)

            # 保存截图到指定路径
            format = os.path.splitext(file_path)[1][1:].lower() or "png"
            screenshot.save(file_path, format=format)
            logging.info(f"截图已保存到 {file_path}")
        except Exception as e:
            logging.error(f"截图失败: {e}")

    @staticmethod
    def take_screenshot_region(region, file_path="region_screenshot.png"):
        """
        截取屏幕的指定区域并保存到指定路径。

        :param region: 一个元组，表示 (left, top, width, height)
        :param file_path: 截图保存的文件路径，默认为当前目录下的 'region_screenshot.png'
        """
        try:
            if not isinstance(region, tuple) or len(region) != 4:
                raise ValueError("region 参数必须是一个包含 4 个整数的元组 (left, top, width, height)。")
            # 使用 pyautogui 截取指定区域
            screenshot = pyautogui.screenshot(region=region)

            # 确保文件路径的目录存在
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)

            # 保存截图到指定路径
            format = os.path.splitext(file_path)[1][1:].lower() or "png"
            screenshot.save(file_path, format=format)
            logging.info(f"区域截图已保存到 {file_path}")
        except Exception as e:
            logging.error(f"区域截图失败: {e}")


# 示例用法（如果直接运行该脚本）
if __name__ == "__main__":
    # 截取全屏
    Screenshot.take_screenshot("full_screenshot.png")

    # 截取指定区域 (左, 上, 宽, 高)
    Screenshot.take_screenshot_region((100, 100, 400, 300), "region_example.png")
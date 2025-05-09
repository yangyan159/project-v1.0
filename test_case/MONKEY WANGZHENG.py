

import os
import re
import subprocess
import time
from datetime import datetime
from PIL import Image  # 用于截图裁剪


class Screenshot:
    """屏幕截图工具类"""

    def __init__(self, save_dir="screenshots", prefix="screenshot"):
        self.save_dir = save_dir
        self.prefix = prefix
        os.makedirs(save_dir, exist_ok=True)
        self.counter = 0  # 自动计数器

    def capture(self, filename=None, delay=0, region=None):
        """
        执行截图操作
        :param filename: 自定义文件名（默认自动生成）
        :param delay: 截图延迟（秒）
        :param region: 截图区域 (x, y, width, height)
        """
        time.sleep(delay)
        self.counter += 1
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        final_filename = filename or f"{self.prefix}_{timestamp}_{self.counter:04d}.png"
        save_path = os.path.join(self.save_dir, final_filename)

        try:
            # 基础截图命令
            cmd = ["adb", "exec-out", "screencap", "-p"]
            with open(save_path, "wb") as f:
                result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, text=False)
                if result.returncode != 0:
                    raise Exception(f"截图命令执行失败，错误码：{result.returncode}")
                if region and all(isinstance(n, int) for n in region):
                    self._crop_image(save_path, region, save_path)  # 裁剪截图
            return save_path
        except Exception as e:
            print(f"截图失败: {str(e)}")
            return None

    def _crop_image(self, image_path, region, output_path):
        with Image.open(image_path) as img:
            cropped_img = img.crop(region)
            cropped_img.save(output_path)


def run_enhanced_monkey_test(package_name, event_count=5000, throttle=18000, screenshot_interval=500,
                             output_dir="monkey_results"):
    """
    增强版Monkey测试脚本
    功能改进：
    - 精准定时截图（基于事件计数器）
    - 智能崩溃检测
    - 详细结果统计
    - 结构化日志记录
    """
    os.makedirs(output_dir, exist_ok=True)
    start_time = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_file = os.path.join(output_dir, f"monkey_log_{start_time}.txt")
    screenshotter = Screenshot(save_dir=os.path.join(output_dir, "screenshots"))
    crash_log = []
    event_counter = 0
    last_screenshot_event = 0
    screenshot_count = 0

    def log(message, level="INFO"):
        """统一日志记录"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}][{level}] {message}"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
        print(log_entry)

    try:
        # 检查设备连接
        devices = subprocess.check_output("adb devices", shell=True).decode()
        if "device" not in devices.split("\n")[1]:
            raise Exception("未检测到已连接的Android设备！")

        # 构建命令
        cmd = (f"adb shell monkey -p {package_name} -v -v --throttle {throttle} "
               f"--ignore-crashes --ignore-timeouts {event_count}")
        log(f"开始执行命令: {cmd}")
        log(f"测试开始时间: {start_time}")
        log(f"目标事件数: {event_count}")

        # 执行命令并实时处理输出
        process = subprocess.Popen(cmd, shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT,
                                   text=True,
                                   bufsize=1)

        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                output = output.strip()
                log(output.strip(), level="DEBUG")

                # 事件计数器更新
                event_match = re.search(r":Events injected:\s+(\d+)", output)
                if event_match:
                    event_counter = int(event_match.group(1))
                    log(f"已执行事件数: {event_counter}", level="PROGRESS")

                # 检测崩溃事件
                for pattern in [r"CRASH", r"Exception", r"ANR", r"Fatal signal", r"Error"]:
                    if re.search(pattern, output, re.IGNORECASE):
                        crash_log.append(output.strip())
                        screenshotter.capture(
                            filename=f"crash_{len(crash_log):04d}.png",
                            delay=0.5
                        )
                        log(f"检测到崩溃: {output.strip()}", level="CRITICAL")
                        break

                # 定时截图
                if screenshot_interval > 0 and event_counter >= last_screenshot_event + screenshot_interval:
                    screenshot_path = screenshotter.capture(
                        filename=f"event_{event_counter}.png",
                        delay=0.5
                    )
                    if screenshot_path:
                        screenshot_count += 1
                        log(f"定时截图: event_{event_counter}.png")
                    last_screenshot_event = event_counter

        if process.returncode != 0:
            log(f"测试异常终止，退出码: {process.returncode}", level="ERROR")
            raise Exception(f"测试异常终止，退出码: {process.returncode}")

    except subprocess.CalledProcessError as e:
        log(f"命令执行失败: {str(e)}", level="ERROR")
    except Exception as e:
        log(f"发生未预期错误: {str(e)}", level="ERROR")

    finally:
        # 生成测试报告
        screenshot_count = len(os.listdir(screenshotter.save_dir)) if os.path.exists(screenshotter.save_dir) else 0
        report_content = f"""测试报告
开始时间: {start_time}
结束时间: {datetime.now().strftime("%Y%m%d-%H%M%S")}
目标事件数: {event_count}
执行事件数: {event_counter}
崩溃次数: {len(crash_log)}
截图数量: {screenshot_count}
测试目录: {os.path.abspath(output_dir)}

崩溃日志:

{''.join(crash_log).encode('utf-8', errors='replace').decode('utf-8') if crash_log else '无'}

结论:
{'测试通过' if len(crash_log) == 0 else '发现崩溃！建议检查日志和截图'}
"""

        report_path = os.path.join(output_dir, f"report_{start_time}.txt")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        log(f"测试报告已生成: {report_path}")


if __name__ == "__main__":
    run_enhanced_monkey_test(
        package_name="com.svw.sc.mos",
        event_count=5000,
        throttle=18000,
        screenshot_interval=500,
        output_dir="monkey_results"
    )
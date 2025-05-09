
import os
import re
import subprocess
import time
from datetime import datetime


class Screenshot:
    """屏幕截图工具类"""

    def __init__(self, save_dir="screenshots", prefix="screenshot"):
        self.save_dir = save_dir
        self.prefix = prefix
        os.makedirs(save_dir, exist_ok=True)

    def capture(self, filename=None, delay=0, region=None):
        """
        执行截图操作
        :param filename: 自定义文件名（默认自动生成）
        :param delay: 截图延迟（秒）
        :param region: 截图区域 (x, y, width, height)
        """
        time.sleep(delay)
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        final_filename = filename if filename else f"{self.prefix}_{timestamp}.png"
        save_path = os.path.join(self.save_dir, final_filename)

        # Use raw string for Windows path
        cmd = f'adb exec-out screencap -p > "{save_path}"'

        try:
            subprocess.check_call(cmd, shell=True)
            return save_path
        except subprocess.CalledProcessError as e:
            print(f"截图失败: {str(e)}")
            return None


def run_enhanced_monkey_test(package_name, event_count=5000, throttle=300,
                             screenshot_interval=500, output_dir="monkey_results"):
    """
   增强版Monkey测试脚本
   :param package_name: 被测包名
   :param event_count: 总事件数
   :param throttle: 事件间隔(ms)
   :param screenshot_interval: 截图间隔事件数
   :param output_dir: 结果输出目录
   """
    # 初始化
    os.makedirs(output_dir, exist_ok=True)
    start_time = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_file = os.path.join(output_dir, f"monkey_log_{start_time}.txt")
    crash_log = []
    screenshotter = Screenshot(save_dir=os.path.join(output_dir, "screenshots"))
    last_screenshot_event = 0
    event_counter = 0

    def log(message, level="INFO"):
        """统一日志记录"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}][{level}] {message}"
        with open(log_file, "a") as f:
            f.write(log_entry + "\n")
        print(log_entry)

    try:
        # 检查设备连接
        devices = subprocess.check_output("adb devices", shell=True).decode()
        if "device" not in devices.split("\n")[1]:
            raise Exception("未检测到已连接的Android设备！")

        # 构建命令
        cmd = (f'adb shell monkey -p {package_name} -v -v --throttle {throttle} '
               f'--ignore-crashes --ignore-timeouts {event_count}')

        log(f"开始执行命令: {cmd}")
        log(f"测试开始时间: {start_time}")
        log(f"目标事件数: {event_count}")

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
                log(output, level="DEBUG")

                # 事件计数器更新
                event_match = re.search(r":(\d+) events", output)
                if event_match:
                    current_events = int(event_match.group(1))
                    event_counter = current_events

                    # 定时截图检查
                    if (screenshot_interval > 0 and
                            current_events >= last_screenshot_event + screenshot_interval):
                        screenshot_path = screenshotter.capture(
                            filename=f"event_{current_events}.png",
                            delay=0.5
                        )
                        if screenshot_path:
                            log(f"定时截图: event_{current_events}.png")
                            last_screenshot_event = current_events

                # 崩溃检测
                crash_keywords = ["CRASH", "Exception", "ANR", "Fatal", "Error"]
                if any(kw in output for kw in crash_keywords):
                    crash_log.append(output)
                    screenshot_path = screenshotter.capture(
                        filename=f"crash_{len(crash_log)}.png",
                        delay=0.5
                    )
                    if screenshot_path:
                        log(f"崩溃截图保存至: {screenshot_path}", level="WARN")
                    log(f"检测到崩溃: {output}", level="ERROR")

        # 检查最终退出状态
        if process.returncode != 0:
            log(f"测试异常终止，退出码: {process.returncode}", level="ERROR")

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
{''.join(crash_log) if crash_log else '无'}

结论:
{'测试通过' if len(crash_log) == 0 else '发现崩溃！建议检查日志和截图'}
"""
        report_path = os.path.join(output_dir, f"report_{start_time}.txt")
        with open(report_path, "w") as f:
            f.write(report_content)
        log(f"测试报告已生成: {report_path}")


if __name__ == "__main__":
    run_enhanced_monkey_test(
        package_name="com.svw.sc.mos",
        event_count=5000,
        throttle=300,
        screenshot_interval=500,
        output_dir="monkey_results"
    )
import os
import re
import subprocess
import time
from datetime import datetime
from base.screenshot_utils import Screenshot  # 假设这是您的实际截图模块


class EnhancedScreenshot:
    """增强的屏幕截图工具类"""

    def __init__(self, save_dir="screenshots", prefix="screenshot"):
        self.save_dir = save_dir
        self.prefix = prefix
        os.makedirs(save_dir, exist_ok=True)
        self.counter = 0  # 新增自动计数器

    def capture(self, filename=None, delay=0, region=None):
        """
        执行截图操作（支持区域截图）
        :param region: (x, y, width, height) 元组
        """
        time.sleep(delay)
        self.counter += 1
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        final_filename = filename or f"{self.prefix}_{timestamp}_{self.counter:04d}.png"
        save_path = os.path.join(self.save_dir, final_filename)

        try:
            # 基础截图命令
            cmd = ["adb", "exec-out", "screencap", "-p"]

            # 添加区域裁剪参数（需要Android 10+）
            if region and all(isinstance(n, int) for n in region):
                cmd += ["--region", f"{region[0]},{region[1]},{region[2]},{region[3]}"]

            with open(save_path, "wb") as f:
                result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, text=False)
                if result.returncode != 0:
                    raise Exception(f"截图命令执行失败，错误码：{result.returncode}")
            return save_path
        except Exception as e:
            print(f"截图失败: {str(e)}")
            return None


def run_enhanced_monkey_test(package_name, event_count=5000, throttle=300,
                             screenshot_interval=500, output_dir="monkey_results"):
    """
    增强版Monkey测试（带详细注释）
    """
    # 初始化配置
    os.makedirs(output_dir, exist_ok=True)
    start_time = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_file = os.path.join(output_dir, f"monkey_log_{start_time}.txt")
    screenshotter = EnhancedScreenshot(save_dir=os.path.join(output_dir, "screenshots"))

    # 初始化状态跟踪
    crash_patterns = [r"CRASH", r"Exception", r"ANR", r"Fatal signal", r"Error"]
    crash_log = []
    event_counter = 0
    last_screenshot = 0

    def log(message, level="INFO"):
        """结构化日志记录"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}][{level}] {message}"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
        print(log_entry)

    try:
        # 设备检查
        devices = subprocess.check_output("adb devices", shell=True).decode()
        if "device" not in devices.lower():
            raise EnvironmentError("未检测到已连接的Android设备！")

        # 构建Monkey命令
        cmd = [
            "adb", "shell", "monkey",
            "-p", package_name,
            "-v", "-v",
            "--throttle", str(throttle),
            "--ignore-crashes",
            "--ignore-timeouts",
            str(event_count)
        ]

        log(f"启动测试命令: {' '.join(cmd)}", level="START")
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        # 实时输出处理
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                # 事件计数解析（更健壮的正则）
                event_match = re.search(r":Events injected:\s+(\d+)", output)
                if event_match:
                    event_counter = int(event_match.group(1))
                    log(f"已执行事件数: {event_counter}", level="PROGRESS")

                # 崩溃检测（多模式匹配）
                for pattern in crash_patterns:
                    if re.search(pattern, output, re.IGNORECASE):
                        crash_log.append(output.strip())
                        screenshotter.capture(
                            filename=f"crash_{len(crash_log):04d}.png",
                            delay=0.5
                        )
                        log(f"检测到崩溃: {output.strip()}", level="CRITICAL")
                        break

                # 定时截图逻辑
                if (event_counter - last_screenshot) >= screenshot_interval:
                    screenshotter.capture(
                        filename=f"event_{event_counter:04d}.png",
                        delay=0.5
                    )
                    last_screenshot = event_counter
                    log(f"定时截图: event_{event_counter:04d}.png", level="DEBUG")

        # 检查最终状态
        if process.returncode != 0:
            raise RuntimeError(f"测试异常终止，退出码: {process.returncode}")

    except Exception as e:
        log(f"发生未预期错误: {str(e)}", level="ERROR")
        raise

    finally:
        # 生成结构化报告
        report_data = {
            "start_time": start_time,
            "end_time": datetime.now().strftime("%Y%m%d-%H%M%S"),
            "target_events": event_count,
            "actual_events": event_counter,
            "crash_count": len(crash_log),
            "screenshot_count": screenshotter.counter,
            "output_dir": os.path.abspath(output_dir),
            "crashes": "\n".join(crash_log) if crash_log else "无",
            "conclusion": "测试通过" if not crash_log else "发现崩溃！建议检查日志和截图"
        }

        report_path = os.path.join(output_dir, f"report_{start_time}.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("# Monkey测试报告\n\n")
            for key, value in report_data.items():
                f.write(f"**{key.replace('_', ' ').title()}**: {value}\n\n")

        log(f"测试报告已生成: {report_path}", level="REPORT")


if __name__ == "__main__":
    run_enhanced_monkey_test(
        package_name="com.svw.sc.mos",
        event_count=5000,
        throttle=300,
        screenshot_interval=500,
        output_dir="monkey_results"
    )
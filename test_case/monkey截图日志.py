import os
import re
# import ran
# import redom
import subprocess
import time
from datetime import datetime
from PIL import Image  # 用于截图裁剪
from base.screenshot_utils import Screenshot
from base.some_module import generate_report  # 替换为实际库名
# from common.custom_logging import custom_logging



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

            # cmd = f"adb exec-out screencap -p > {save_path}"
            # if region:
            #     x, y, w, h = region
            #     cmd = f"adb shell screencap -p | sed -n '1p' | base64 -d > {save_path}"
            #     # 添加区域裁剪命令（需要Android设备支持）
            #     # 此处需要设备root权限或额外工具支持区域截图
            #     # 建议改用Python图像处理库进行后期裁剪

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
                    if region:
                        self._crop_image(save_path, region, save_path)  # 裁剪截图
                return save_path
            except Exception as e:
                print(f"截图失败: {str(e)}")
                return None

            def _crop_image(self, image_path, region, output_path):
                with Image.open(image_path) as img:
                    cropped_img = img.crop(region)
                    cropped_img.save(output_path)
            #     subprocess.check_call(cmd, shell=True, encoding='utf-8')
            #     return save_path
            # except subprocess.CalledProcessError as e:
            #     error_msg = e.stderr.decode('utf-8', errors='replace') if e.stderr else str(e)
            #     print(f"截图失败: {error_msg}")
            #     # print(f"截图失败: {str(e)}")
            #     return None

        # def validate_time_format(time_str):
        #         """时间格式验证函数"""
        #         try:
        #             datetime.strptime(time_str, "%Y%m%d-%H%M%S")
        #             return True
        #         except ValueError:
        #             return False


def run_enhanced_monkey_test(package_name, event_count=5000, throttle=300, screenshot_interval=500,
                             output_dir="monkey_results"):
    """
   增强版Monkey测试脚本
   功能改进：
   - 精准定时截图（基于事件计数器）
   - 智能崩溃检测
   - 详细结果统计
   - 结构化日志记录

   :param package_name: 被测包名
   :param event_count: 总事件数
   :param throttle: 事件间隔(ms)
   :param screenshot_interval: 截图间隔事件数
   :param output_dir: 结果输出目录
   """
    # # 前置校验（新增）
    # if not validate_time_format(datetime.now().strftime("%Y%m%d-%H%M%S")):
    #     raise ValueError("系统时间格式异常，请检查系统时间设置")
    # 初始化
    os.makedirs(output_dir, exist_ok=True)
    start_time = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_file = os.path.join(output_dir, f"monkey_log_{start_time}.txt")
    screenshotter = Screenshot(save_dir=os.path.join(output_dir, "screenshots"))
    crash_log = []
    event_counter = 0
    last_screenshot = 0
    crash_count = 0
    screenshot_count = 0
    # screenshotter = Screenshot(save_dir=os.path.join(output_dir, r"my_screenshots"))  #  使用原始字符串
    screenshotter = Screenshot(save_dir=os.path.join(output_dir, "screenshots"))
    # 初始化状态跟踪
    crash_patterns = [r"CRASH", r"Exception", r"ANR", r"Fatal signal", r"Error"]
    crash_log = []
    event_counter = 0
    last_screenshot = 0

    # # 在日志记录处添加校验（新增）
    # if not validate_time_format(start_time):
    #     raise ValueError(f"生成的时间戳格式错误: {start_time}")

    def log(message, level="INFO"):
        """统一日志记录"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}][{level}] {message}"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
        print(log_entry)
        # with open(log_file, "a") as f:
        #     f.write(f"[{datetime.now().strftime('%H:%M:%S')}] {message}\n")
        # print(message)

    try:
        # 检查设备连接
        devices = subprocess.check_output("adb devices", shell=True).decode()
        if "device" not in devices.split("\n")[1]:
            raise Exception("未检测到已连接的Android设备！")
        # 构建命令
        cmd = (f"adb shell monkey -p {package_name} -v -v --throttle {throttle} "
               f"--ignore-crashes --ignore-timeouts {event_count}")
        log(f"开始执行命令: {' '.join(cmd)}")
        log(f"测试开始时间: {start_time}")
        log(f"目标事件数: {event_count}")
        log(f"启动测试命令: {' '.join(cmd)}", level="START")

        # 执行命令并实时处理输出
        process = subprocess.Popen(cmd, shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT,
                                   text=True,
                                   bufsize=1)
        # 实时输出处理
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                output = output.strip()
                # 实时日志记录
                log(output.strip(), level="DEBUG")
                # 事件计数器更新
                # event_match = re.search(r":(\d+) events", output)
                event_match = re.search(r":Events injected:\s+(\d+)", output)
                if event_match:
                    counter_event = int(event_match.group(1))
                    log(f"已执行事件数: {event_counter}", level="PROGRESS")
                # # 事件计数器更新（从输出解析当前事件数）
                # match = re.search(r":(\d+) events", output)
                # if match:
                #     current_events = int(match.group(1))
                #     event_counter = current_events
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
                   # if "CRASH" in output or "Exception" in output:
                   #  CRASH_KEYWORDS = ["CRASH", "Exception", "ANR", "Fatal", "Error"]
                   #  if any(kw in output for kw in CRASH_KEYWORDS):
                   #      crash_count += 1
                   #      crash_log.append(output)
                        # 崩溃截图逻辑
                        # screenshot_path = screenshotter.capture(
                        #     filename=f"crash_{crash_count}.png",
                        #     delay=0.5
                        # )
                # 触发截图
                Screenshot(f"crash_{crash_count}")
                # 定时截图
                if event_count > 0 and screenshot_interval > 0:
                    current_events = process.poll()
                    if current_events is not None and current_events % screenshot_interval == 0:
                        screenshot_count += 1
                        Screenshot(f"event_{screenshot_count}")
                # 定时截图检查
                if (screenshot_interval > 0 and
                        current_events >= last_screenshot_event + screenshot_interval):
                    screenshot_path = screenshotter.capture(
                        filename=f"event_{current_events}.png",
                        delay=0.5
                    )
                    if screenshot_path:
                        screenshot_count += 1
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
                    # # 初始化截图工具
                    #  screenshotter = Scrjava -versioneenshot(save_dir="base", prefix="my_screenshots")
                    #
                    #  # 全屏截图（自动命名）
                    #  screenshotter.capture_with_count()
                    #
                    #  # 延迟2秒后截图（自定义文件名）
                    #  screenshotter.capture(filename="homepage.png", delay=2)
                    #
                    #  # 截取特定区域（例如：浏览器标签页）
                    #  region = (100, 50, 800, 600)  # (x, y, width, height)
                    #  screenshotter.capture(filename="browser_tab.png", region=region)
                # # 等待命令完成
                # exit_code = process.poll()
                # if exit_code != 0:
                #     raise Exception(f"测试异常终止，退出码: {exit_code}")
                # 检查最终退出状态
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
        # 截图数量: {len(os.listdir(screenshotter.save_dir)) if os.path.exists(screenshotter.save_dir) else 0}
        截图数量: {screenshot_count}
        测试目录: {os.path.abspath(output_dir)}

        崩溃日志:
        
        {''.join(crash_log).encode('utf-8', errors='replace').decode('utf-8') if crash_log else '无'}
 
        结论:
        {'测试通过' if len(crash_log) == 0 else '发现崩溃！建议检查日志和截图'}
         """

        def print_crash_log():
            """打印完整的崩溃日志"""
            print("\n=== 完整崩溃日志 ===")
            for i, log_entry in enumerate(crash_log, 1):
                print(f"【崩溃{i}】{log_entry}")

        report_path = os.path.join(output_dir, f"report_{start_time}.txt")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        log(f"测试报告已生成: {report_path}")

    # if __name__ == "__main__":
    #     run_enhanced_monkey_test(
    #         package_name="com.svw.sc.mos",
    #         event_count=5000,
    #         throttle=300,
    #         screenshot_interval=500,
    #         output_dir="monkey_results"
    #     )
    if __name__ == "__main__":
        def run_enhanced_monkey_test(
                package_name="com.svw.sc.mos",
                event_count=5000,
                throttle=3,
                screenshot_interval=500,
                output_dir="monkey_results"
        ):
            # === 初始化变量 ===
            current_events = 0  # 显式初始化
            event_count = 0
            try:
                # === 执行ADB命令 ===
                adb_command = ["adb", "shell", "monkey", "-p", "com.svw.sc.mos", "-v", "-v", "--throttle", "3",
                               "--ignore-crashes", "--ignore-timeouts", "5000"]
                result = subprocess.run(
                    adb_command,
                    capture_output=True,
                    text=True,
                    timeout=300  # 设置超时防止卡死
                )
                output = result.stdout
                # === 解析Monkey输出 ===
                if "Events injected" in output:
                    # 使用正则提取事件数（根据你的实际输出调整正则）
                    events_match = re.search(r"Events injected:\s+(\d+)", output)
                    if events_match:
                        current_events = int(events_match.group(1))
                    else:
                        print("[WARN] 未检测到事件数，使用默认值0")
                else:
                    print("[WARN] Monkey输出格式异常")
                    current_events = 0  # 兜底逻辑

            except subprocess.TimeoutExpired:
                print("[ERROR] ADB命令超时")
                current_events = 0
            except Exception as e:
                print(f"[ERROR] 未知异常: {str(e)}")
                current_events = 0
            finally:
                # === 生成报告 ===
                generate_report(current_events)  # 确保这个函数能接收current_events参数
                print(f"[INFO] 测试报告已生成，共执行事件数: {current_events}")
                print_crash_log()  # 添加日志打印


# def take_screenshot(suffix):
#     """执行截图操作"""
#     timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
#     filename = f"screenshot_{timestamp}_{suffix}.png"
#     cmd = f"adb exec-out screencap -p > {filename}"
#     try:
#         subprocess.check_call(cmd, shell=True)
#         log(f"截图已保存: {filename}")
#     except subprocess.CalledProcessError:
#         log("截图失败，请检查设备连接")

# def generate_report(output_dir, start_time, crash_count, total_events, screenshot_count):
#     """生成结构化测试报告"""
#     report_content = f"""测试报告
# 开始时间: {start_time}
# 结束时间: {datetime.now().strftime("%Y%m%d-%H%M%S")}
# 目标事件数: {total_events}
# 执行事件数: {total_events}
# 崩溃次数: {crash_count}
# 截图数量: {screenshot_count}
# 测试目录: {os.path.abspath(output_dir)}
# 崩溃日志:
# {'\n'.join(crash_log).encode('utf-8', errors='replace').decode('utf-8') if crash_log else '无'}
#
#  结论:
#  {'测试通过' if crash_count == 0 else '发现崩溃！建议检查日志和截图'}
#  """
#    report_path = os.path.join(output_dir, f"report_{start_time}.txt")
# with open(report_path, "w") as f:
#     f.write(report_content)
# log(f"测试报告已生成: {report_path}")

# # 使用示例
# if __name__ == "__main__":
#     run_enhanced_monkey_test(
#         package_name="com.svw.sc.mos",
#         event_count=5000,
#         throttle=300,
#         screenshot_interval=500,
#         output_dir="monkey_results"
#     )

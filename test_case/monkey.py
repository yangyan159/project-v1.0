import os
import random
import subprocess


def run_monkey_test(package_name, event_count=5000, throttle=3):
    """
    使用Python调用ADB Monkey命令
    :param package_name: 被测应用包名（如：com.example.myapp）
    :param event_count: 事件数量（默认：5000）
    :param throttle: 事件间隔(h)（默认：3）
    """
    cmd = f"adb shell monkey -p {package_name} -v --throttle {throttle} {event_count}"
    print(f"执行命令: {cmd}")

    try:
        # 执行命令并捕获输出
        result = subprocess.run(cmd, shell=True, check=True,
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE,
                                text=True)
        print("测试完成!")
        print("输出结果:", result.stdout)
    except subprocess.CalledProcessError as e:
        print("测试出错!")
        print("错误输出:", e.stderr)


# 使用示例
run_monkey_test("com.svw.sc.mos", event_count=5000, throttle=3)
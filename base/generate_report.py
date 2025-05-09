

import os
from datetime import datetime, timedelta  # 确保导入 timedelta 和 datetime
from base.some_module import generate_report


if __name__ == "__main__":
    # 模拟测试数据
    output_dir = "monkey_results"
    start_time = datetime.now().strftime("%Y%m%d-%H%M%S")
    end_time = (datetime.now() + timedelta(seconds=5)).strftime("%Y%m%d-%H%M%S")  # 模拟结束时间
    total_events = 5000
    crash_count = 2
    screenshot_count = 10
    crash_log = [
        "CRASH: java.lang.NullPointerException",
        "ANR: Application Not Responding"
    ]

    # 调用生成报告函数
    generate_report(
        output_dir=output_dir,
        start_time=start_time,
        end_time=end_time,
        total_events=total_events,
        crash_count=crash_count,
        screenshot_count=screenshot_count,
        crash_log=crash_log
    )
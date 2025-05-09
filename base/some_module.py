

import os
from datetime import datetime


def generate_report(output_dir, start_time, end_time, total_events, crash_count, screenshot_count, crash_log=None):
    """
    生成结构化测试报告

    :param output_dir: 输出目录
    :param start_time: 测试开始时间
    :param end_time: 测试结束时间
    :param total_events: 执行的事件总数
    :param crash_count: 崩溃次数
    :param screenshot_count: 截图数量
    :param crash_log: 崩溃日志（可选，列表形式）
    """
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 格式化崩溃日志
    crash_log_content = "\n".join(crash_log) if crash_log else "无"

    # 报告内容
    report_content = f"""测试报告
----------------------------------------
开始时间: {start_time}
结束时间: {end_time}
目标事件数: {total_events}
执行事件数: {total_events}
崩溃次数: {crash_count}
截图数量: {screenshot_count}
测试目录: {os.path.abspath(output_dir)}

崩溃日志:
{crash_log_content}

结论:
{'测试通过' if crash_count == 0 else '发现崩溃！建议检查日志和截图'}
----------------------------------------
"""

    # 保存报告到文件
    report_path = os.path.join(output_dir, f"report_{start_time}.txt")
    try:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        print(f"[INFO] 测试报告已生成: {report_path}")
    except Exception as e:
        print(f"[ERROR] 生成报告失败: {str(e)}")
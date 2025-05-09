
# import subprocess
#
# # 调用 D:\python.exe 执行 script.py
# subprocess.run(['D:\\python.exe', 'D:\\另一个脚本路径\\script.py'])

import subprocess


def run_script():
    script_path = r'D:\path\to\your\script.py'
    try:
        result = subprocess.run([r'D:\python.exe', script_path], capture_output=True, text=True, check=True)
        print("Output:", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Error:", e.stderr)


if __name__ == "__main__":
    run_script()


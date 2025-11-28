# -*- coding: utf-8 -*-
"""
测试执行脚本，用于一键运行测试并生成报告

此脚本是测试执行的入口点，主要功能：
1. 提供命令行界面运行测试用例
2. 自动生成Allure测试报告
3. 自动生成HTML日志报告
4. 自动打开浏览器查看测试报告
5. 提供详细的执行日志和错误处理
"""

import os
import sys
import time
import subprocess
import webbrowser
from utils.logger import TestLogger


def run_tests():
    """
    运行测试并生成Allure报告

    执行流程：
    1. 运行pytest测试并收集结果
    2. 生成Allure报告
    3. 自动打开浏览器查看报告

    :return: 无返回值
    :raises subprocess.SubprocessError: 当子进程执行失败时可能抛出异常
    :raises OSError: 当文件操作失败时可能抛出异常
    """
    print("\n=================== 开始执行自动化测试 ===================\n")

    try:
        # 创建Allure结果目录，用于存储测试结果数据
        if not os.path.exists("allure-results"):
            os.makedirs("allure-results")
            print("已创建allure-results目录，用于存储测试结果数据")

        # 构建pytest命令，用于运行测试并生成Allure报告数据
        # sys.executable 确保使用当前Python解释器
        # 创建报告目录
        reports_dir = "reports"
        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir)
            print(f"已创建{reports_dir}目录，用于存储HTML报告")
            
        pytest_cmd = [
            sys.executable, "-m", "pytest",
            "tests2/",  # 指定测试目录
            "--alluredir=./allure-results",  # 指定Allure结果目录
            "--html=./reports/pytest_html_report.html",  # 指定HTML报告路径
            "-v"  # 详细输出模式
        ]

        print(f"执行命令: {' '.join(pytest_cmd)}")

        # 执行pytest命令，捕获标准输出和错误输出
        process = subprocess.run(pytest_cmd, capture_output=True, text=True,encoding='utf-8')

        # 输出测试执行结果
        print("\n测试执行输出:")
        print(process.stdout)

        # 如果有错误信息，则输出错误信息
        if process.stderr:
            print("\n测试执行过程中的错误信息:")
            print(process.stderr)

        # 检查测试执行状态
        if process.returncode != 0:
            print(f"\n警告：测试执行返回非零状态码: {process.returncode}，可能有测试失败")
        else:
            print("\n测试执行完成，所有测试通过！")

        # 生成Allure HTML报告
        print("\n=================== 生成测试报告 ===================\n")

        # 检查是否安装了allure命令
        try:
            # 创建报告目录（如果不存在）
            if not os.path.exists("allure-report"):
                os.makedirs("allure-report")
                print("已创建allure-report目录，用于存储HTML报告")

            # 构建生成报告的命令
            # --clean 参数会清除之前的报告
            allure_cmd = ["allure", "generate", "allure-results", "-o", "allure-report", "--clean"]
            print(f"执行命令: {' '.join(allure_cmd)}")

            # 执行命令生成报告
            subprocess.run(allure_cmd, check=True,encoding='utf-8')
            print("Allure报告生成成功！")

            # 自动打开浏览器查看报告
            print("\n=================== 打开测试报告 ===================\n")
            # 获取报告的绝对路径
            report_path = os.path.join(os.getcwd(), "allure-report", "index.html")
            print(f"报告路径: {report_path}")

            # 使用默认浏览器打开报告
            webbrowser.open(f"file://{report_path}")
            print("已在浏览器中打开测试报告")
            
            # 导出日志HTML报告
            try:
                print("\n=================== 生成日志HTML报告 ===================\n")
                log_html_path = TestLogger.export_all_logs_to_html()
                print(f"日志HTML报告生成成功：{log_html_path}")
                
                # 打开日志HTML报告
                webbrowser.open(f"file://{log_html_path}")
                print("已在浏览器中打开日志HTML报告")
            except Exception as e:
                print(f"警告：生成日志HTML报告时出错: {str(e)}")
                print("继续执行其他操作...")

        except FileNotFoundError:
            # 处理allure命令未找到的情况
            print("错误：未找到allure命令，请确保已安装Allure并添加到PATH环境变量")
            print("可以通过运行以下命令手动生成报告：")
            print("allure generate allure-results -o allure-report --clean")
            print("\n报告数据已保存在allure-results目录中")

        except subprocess.SubprocessError as e:
            # 处理子进程执行失败的情况
            print(f"错误：生成Allure报告时出错: {str(e)}")
            print("报告数据已保存在allure-results目录中，可以手动生成报告")

    except Exception as e:
        # 捕获所有其他异常
        print(f"\n执行测试过程中发生错误: {str(e)}")
        print("请检查测试环境配置和测试用例代码")

    print("\n=================== 测试执行完成 ===================\n")


if __name__ == "__main__":
    # 脚本作为主程序运行时执行测试
    print("开始执行Web UI自动化测试...")
    # 提示用户正在使用本地ChromeDriver
    print("注意：系统将使用项目根目录下的chromedriver.exe作为浏览器驱动")
    try:
        # 调用测试执行函数
        run_tests()
        print("\n测试执行完成！")
    except KeyboardInterrupt:
        # 处理用户中断（Ctrl+C）
        print("\n测试被用户中断！")
    except Exception as e:
        # 处理所有未捕获的异常
        print(f"\n测试执行过程中发生未预期的错误: {str(e)}")
    finally:
        print("\n=================== 测试会话结束 ===================\n")
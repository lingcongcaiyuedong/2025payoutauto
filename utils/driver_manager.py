# # 🚗 WebDriver管理器 🚗
# # 这个类负责WebDriver的初始化和关闭
# # 就像是浏览器的管家，负责打开和关闭浏览器
#
# import os
# import allure
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from dotenv import load_dotenv
#
# # 加载环境变量
# load_dotenv()
#
# class DriverManager:
#     """WebDriver管理器，负责WebDriver的初始化和关闭"""
#
#     @staticmethod
#     def init_driver():
#         """初始化WebDriver
#
#         就像是启动一个浏览器，准备开始测试
#
#         Returns:
#             WebDriver: 初始化好的WebDriver实例
#         """
#         with allure.step("初始化WebDriver"):
#             # 从环境变量获取配置
#             browser = os.getenv('BROWSER', 'chrome')
#             headless = os.getenv('HEADLESS', 'False').lower() == 'true'
#             mobile_width = int(os.getenv('MOBILE_WIDTH', 400))
#             mobile_height = int(os.getenv('MOBILE_HEIGHT', 800))
#             mobile_pixel_ratio = float(os.getenv('MOBILE_PIXEL_RATIO', 3.0))
#             mobile_user_agent = os.getenv('MOBILE_USER_AGENT', 'Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36')
#             implicit_wait = int(os.getenv('IMPLICIT_WAIT', 10))
#             page_load_timeout = int(os.getenv('PAGE_LOAD_TIMEOUT', 30))
#             script_timeout = int(os.getenv('SCRIPT_TIMEOUT', 30))
#
#             # 设置移动设备模拟参数
#             mobile_emulation = {
#                 "deviceMetrics": { "width": mobile_width, "height": mobile_height, "pixelRatio": mobile_pixel_ratio },
#                 "userAgent": mobile_user_agent
#             }
#
#             # 配置Chrome选项
#             options = webdriver.ChromeOptions()
#             options.add_experimental_option("mobileEmulation", mobile_emulation)
#
#             # 设置无头模式（如果需要）
#             if headless:
#                 options.add_argument("--headless")
#                 options.add_argument("--disable-gpu")
#
#             # 设置ChromeDriver路径
#             chrome_driver_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'chromedriver.exe')
#             service = Service(executable_path=chrome_driver_path)
#
#             # 创建WebDriver实例
#             driver = webdriver.Chrome(service=service, options=options)
#
#             # 设置超时时间
#             driver.implicitly_wait(implicit_wait)
#             driver.set_page_load_timeout(page_load_timeout)
#             driver.set_script_timeout(script_timeout)
#
#             # 最大化窗口
#             # driver.maximize_window()
#
#             return driver
#
#     @staticmethod
#     def quit_driver(driver):
#         """关闭WebDriver
#
#         就像是关闭浏览器，结束测试
#
#         Args:
#             driver (WebDriver): 要关闭的WebDriver实例
#         """
#         with allure.step("关闭WebDriver"):
#             if driver:
#                 driver.quit()

"""多线程"""
import os
import uuid  # 用于生成唯一标识，隔离线程资源
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import WebDriverException
from dotenv import load_dotenv

# 加载环境变量（确保多线程下也能正确读取）
load_dotenv(override=True)  # override=True确保重新加载最新配置


class DriverManager:
    """支持多线程的WebDriver管理器，确保每个线程独立初始化浏览器"""

    @staticmethod
    def init_driver():
        """初始化WebDriver（为每个线程创建独立实例）

        Returns:
            WebDriver: 初始化好的WebDriver实例
            None: 若初始化失败

        解决多线程问题的核心优化：
        1. 为每个线程生成独立的用户数据目录，避免缓存/配置冲突
        2. 禁用自动化特征检测，防止浏览器行为异常
        3. 增强异常捕获和日志输出，方便排查启动失败原因
        """
        thread_id = uuid.uuid4().hex[:8]  # 生成短唯一标识，区分线程
        with allure.step(f"初始化WebDriver（线程标识：{thread_id}）"):
            try:
                # 1. 读取环境变量（带默认值，避免配置缺失）
                browser = os.getenv('BROWSER', 'chrome').lower()
                headless = os.getenv('HEADLESS', 'False').lower() in ('true', '1')
                mobile_width = int(os.getenv('MOBILE_WIDTH', 400))
                mobile_height = int(os.getenv('MOBILE_HEIGHT', 800))
                mobile_pixel_ratio = float(os.getenv('MOBILE_PIXEL_RATIO', 3.0))
                mobile_user_agent = os.getenv(
                    'MOBILE_USER_AGENT',
                    'Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36'
                )
                implicit_wait = int(os.getenv('IMPLICIT_WAIT', 10))
                page_load_timeout = int(os.getenv('PAGE_LOAD_TIMEOUT', 30))
                script_timeout = int(os.getenv('SCRIPT_TIMEOUT', 30))

                # 2. 打印初始化信息（方便排查配置问题）
                print(f"\n[线程{thread_id}] 初始化配置：")
                print(f"  浏览器: {browser} | 无头模式: {'启用' if headless else '禁用'}")
                print(f"  驱动路径: 即将解析...")

                # 3. 仅支持Chrome（多线程兼容性更好）
                if browser != 'chrome':
                    raise ValueError(f"多线程模式暂不支持浏览器：{browser}，请使用chrome")

                # 4. 配置Chrome选项（核心：线程隔离）
                options = webdriver.ChromeOptions()

                # 4.1 移动设备模拟（保持原有功能）
                mobile_emulation = {
                    "deviceMetrics": {
                        "width": mobile_width,
                        "height": mobile_height,
                        "pixelRatio": mobile_pixel_ratio
                    },
                    "userAgent": mobile_user_agent
                }
                options.add_experimental_option("mobileEmulation", mobile_emulation)

                # 4.2 多线程隔离关键配置
                # 为每个线程创建独立的用户数据目录（避免缓存/登录状态冲突）
                user_data_dir = os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    f"thread_user_data_{thread_id}"
                )
                options.add_argument(f"--user-data-dir={user_data_dir}")
                # 禁用自动化控制特征（避免网站检测到自动化工具）
                options.add_experimental_option("excludeSwitches", ["enable-automation"])
                options.add_experimental_option("useAutomationExtension", False)
                options.add_argument("--disable-blink-features=AutomationControlled")

                # 4.3 无头模式配置（明确提示是否启用）
                if headless:
                    options.add_argument("--headless=new")  # 新版无头模式（更稳定）
                    options.add_argument("--disable-gpu")
                    options.add_argument("--window-size=1920,1080")  # 无头模式需指定窗口大小
                    print(f"  无头模式已启用（浏览器窗口不可见）")

                # 5. 配置ChromeDriver路径（确保多线程都能访问）
                # 从项目根目录下的chromedriver.exe获取路径（适配不同线程的工作目录）
                current_file_path = os.path.abspath(__file__)
                project_root = os.path.dirname(os.path.dirname(current_file_path))  # 向上两级找项目根目录
                chrome_driver_path = os.path.join(project_root, 'chromedriver.exe')

                # 检查驱动是否存在
                if not os.path.exists(chrome_driver_path):
                    raise FileNotFoundError(f"ChromeDriver不存在：{chrome_driver_path}，请检查路径")
                print(f"  驱动路径: {chrome_driver_path}")

                # 6. 初始化WebDriver
                service = Service(executable_path=chrome_driver_path)
                driver = webdriver.Chrome(service=service, options=options)

                # 7. 设置超时（确保每个线程的超时独立）
                driver.implicitly_wait(implicit_wait)
                driver.set_page_load_timeout(page_load_timeout)
                driver.set_script_timeout(script_timeout)

                # 8. 记录线程标识（方便后续定位问题）
                driver.thread_id = thread_id  # 给driver绑定线程标识
                print(f"[线程{thread_id}] WebDriver初始化成功")
                return driver

            except WebDriverException as e:
                # 捕获Selenium相关异常（如驱动版本不匹配、浏览器启动失败）
                error_msg = f"[线程{thread_id}] WebDriver初始化失败（Selenium错误）：{str(e)}"
                print(error_msg)
                allure.attach(error_msg, "初始化错误", allure.attachment_type.TEXT)
                return None
            except Exception as e:
                # 捕获其他异常（如配置错误、路径错误）
                error_msg = f"[线程{thread_id}] WebDriver初始化失败：{str(e)}"
                print(error_msg)
                allure.attach(error_msg, "初始化错误", allure.attachment_type.TEXT)
                return None

    @staticmethod
    def quit_driver(driver):
        """关闭WebDriver（确保线程资源释放）

        Args:
            driver (WebDriver): 要关闭的WebDriver实例
        """
        if not driver:
            return

        thread_id = getattr(driver, 'thread_id', '未知')  # 获取之前绑定的线程标识
        with allure.step(f"关闭WebDriver（线程标识：{thread_id}）"):
            try:
                driver.quit()
                print(f"[线程{thread_id}] WebDriver已成功关闭")

                # 清理线程专属的用户数据目录（可选，避免磁盘占用）
                user_data_dir = driver.capabilities.get('chrome', {}).get('userDataDir')
                if user_data_dir and os.path.exists(user_data_dir):
                    import shutil
                    shutil.rmtree(user_data_dir, ignore_errors=True)
                    print(f"[线程{thread_id}] 已清理用户数据目录：{user_data_dir}")

            except Exception as e:
                error_msg = f"[线程{thread_id}] 关闭WebDriver失败：{str(e)}"
                print(error_msg)
                allure.attach(error_msg, "关闭错误", allure.attachment_type.TEXT)

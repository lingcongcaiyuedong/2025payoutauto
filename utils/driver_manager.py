# 🚗 WebDriver管理器 🚗
# 这个类负责WebDriver的初始化和关闭
# 就像是浏览器的管家，负责打开和关闭浏览器

import os
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class DriverManager:
    """WebDriver管理器，负责WebDriver的初始化和关闭"""
    
    @staticmethod
    def init_driver():
        """初始化WebDriver
        
        就像是启动一个浏览器，准备开始测试
        
        Returns:
            WebDriver: 初始化好的WebDriver实例
        """
        with allure.step("初始化WebDriver"):
            # 从环境变量获取配置
            browser = os.getenv('BROWSER', 'chrome')
            headless = os.getenv('HEADLESS', 'False').lower() == 'true'
            mobile_width = int(os.getenv('MOBILE_WIDTH', 400))
            mobile_height = int(os.getenv('MOBILE_HEIGHT', 800))
            mobile_pixel_ratio = float(os.getenv('MOBILE_PIXEL_RATIO', 3.0))
            mobile_user_agent = os.getenv('MOBILE_USER_AGENT', 'Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36')
            implicit_wait = int(os.getenv('IMPLICIT_WAIT', 10))
            page_load_timeout = int(os.getenv('PAGE_LOAD_TIMEOUT', 30))
            script_timeout = int(os.getenv('SCRIPT_TIMEOUT', 30))
            
            # 设置移动设备模拟参数
            mobile_emulation = {
                "deviceMetrics": { "width": mobile_width, "height": mobile_height, "pixelRatio": mobile_pixel_ratio },
                "userAgent": mobile_user_agent
            }
            
            # 配置Chrome选项
            options = webdriver.ChromeOptions()
            options.add_experimental_option("mobileEmulation", mobile_emulation)
            
            # 设置无头模式（如果需要）
            if headless:
                options.add_argument("--headless")
                options.add_argument("--disable-gpu")
            
            # 设置ChromeDriver路径
            chrome_driver_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'chromedriver.exe')
            service = Service(executable_path=chrome_driver_path)
            
            # 创建WebDriver实例
            driver = webdriver.Chrome(service=service, options=options)
            
            # 设置超时时间
            driver.implicitly_wait(implicit_wait)
            driver.set_page_load_timeout(page_load_timeout)
            driver.set_script_timeout(script_timeout)
            
            # 最大化窗口
            # driver.maximize_window()
            
            return driver
    
    @staticmethod
    def quit_driver(driver):
        """关闭WebDriver
        
        就像是关闭浏览器，结束测试
        
        Args:
            driver (WebDriver): 要关闭的WebDriver实例
        """
        with allure.step("关闭WebDriver"):
            if driver:
                driver.quit()
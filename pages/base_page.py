# 🌟 基础页面类 🌟
# 这个类是所有页面对象的父类，包含了通用的页面操作方法
# 就像是所有页面的"蓝图"，定义了页面应该有的基本功能

import os
import time
import allure
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver import ActionChains
from dotenv import load_dotenv

from get_h5_url import get_h5_url

# 加载环境变量
load_dotenv()

class BasePage:
    """基础页面类，所有页面对象的父类"""
    
    # 从环境变量获取基础URL
    BASE_URL = os.getenv('BASE_URL')
    
    def __init__(self, driver):
        """初始化基础页面
        
        就像是给页面对象配置一个"驾驶员"，让它能够操作浏览器
        
        Args:
            driver (WebDriver): WebDriver实例
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, int(os.getenv('IMPLICIT_WAIT', 10)))
    
    def open(self, url_path=""):
        """打开页面
        
        就像是在浏览器中输入网址并按下回车键
        
        Args:
            url_path (str, optional): URL路径，将与BASE_URL拼接。默认为空字符串。
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        # full_url = f"{self.BASE_URL}/{url_path}" if url_path else self.BASE_URL
        full_url = get_h5_url(disable_proxy=True, max_retries=2)
        with allure.step(f"打开页面: {full_url}"):
            self.driver.execute_cdp_cmd("Network.enable", {})
            self.driver.get(full_url)
        return self

    # 监听请求发送（可获取请求参数）
    def handle_request(self,params):
        request = params["request"]
        print(f"请求URL: {request['url']}")
        print(f"请求方法: {request['method']}")
        print(f"请求参数: {request.get('postData', '无')}\n")

    # 监听响应接收（可获取返回数据）
    def handle_response(self,params):
        request_id = params["requestId"]
        # 获取响应详情
        response = self.driver.execute_cdp_cmd(
            "Network.getResponseBody", {"requestId": request_id}
        )
        print(f"响应URL: {params['response']['url']}")
        print(f"响应状态: {params['response']['status']}")
        print(f"响应数据: {response['body'][:500]}...\n")  # 打印前500字符

    # # 注册事件回调
    # driver.add_cdp_listener("Network.requestWillBeSent", handle_request)
    # driver.add_cdp_listener("Network.responseReceived", handle_response)




    def find_element(self, locator):
        """查找元素
        
        就像是在页面上寻找一个特定的按钮或输入框
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            WebElement: 找到的元素
            
        Raises:
            NoSuchElementException: 如果元素未找到
        """
        with allure.step(f"查找元素: {locator}"):
            try:
                return self.wait.until(EC.presence_of_element_located(locator))
            except TimeoutException:
                allure.attach(
                    self.driver.get_screenshot_as_png(),
                    name="元素未找到截图",
                    attachment_type=allure.attachment_type.PNG
                )
                raise NoSuchElementException(f"元素未找到: {locator}")
    
    def find_elements(self, locator):
        """查找多个元素
        
        就像是在页面上寻找所有符合条件的按钮或输入框
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            list: 找到的元素列表
        """
        with allure.step(f"查找多个元素: {locator}"):
            try:
                return self.wait.until(EC.presence_of_all_elements_located(locator))
            except TimeoutException:
                return []
    
    def click(self, locator):
        """点击元素
        
        就像是用鼠标点击页面上的按钮
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"点击元素: {locator}"):
            element = self.find_element(locator)
            element.click()
        return self
    
    def js_click(self, locator):
        """使用JavaScript点击元素
        
        有时候普通点击不起作用，这就像是用魔法棒点击按钮
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"使用JavaScript点击元素: {locator}"):
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].click();", element)
        return self
    
    def js_click_by_index(self, locator, index):
        """使用JavaScript点击指定索引的元素
        
        当页面上有多个相同类型的按钮时，这就像是用魔法棒点击第N个按钮
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            index (int): 元素索引
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"使用JavaScript点击第{index}个元素: {locator}"):
            elements = self.find_elements(locator)
            if index < len(elements):
                self.driver.execute_script("arguments[0].click();", elements[index])
            else:
                raise IndexError(f"索引{index}超出元素列表范围(0-{len(elements)-1})")

        return self
    
    def input_text(self, locator, text):
        """在元素中输入文本
        
        就像是在输入框中敲击键盘
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            text (str): 要输入的文本
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"在元素{locator}中输入文本: {text}"):
            element = self.find_element(locator)
            # 使用多种方式清空输入框，确保输入框完全清空
            try:
                # 使用JavaScript清空
                self.driver.execute_script("arguments[0].value = '';", element)
                # 使用clear方法清空
                element.clear()
                # 额外检查是否清空成功
                current_value = element.get_attribute('value')
                if current_value:
                    # 如果仍有值，使用键盘操作清空
                    from selenium.webdriver.common.keys import Keys
                    element.send_keys(Keys.CONTROL + "a")
                    element.send_keys(Keys.DELETE)
            except Exception as e:
                print(f"清空输入框时出错: {e}")
            # 输入新文本
            element.send_keys(text)
        return self

    def inputs_text(self, locator, index, text):
        """在指定索引的元素中输入文本

        就像是在多个相同类型的输入框中选择一个进行输入

        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            index (int): 元素索引
            text (str): 要输入的文本

        Returns:
            BasePage: 当前页面对象，支持链式调用
            
        Raises:
            IndexError: 如果索引超出元素列表范围
        """

        with allure.step(f"在第{index}个元素{locator}中输入文本: {text}"):
            elements = self.find_elements(locator)
            if index < len(elements):
                element = elements[index]
                # 使用多种方式清空输入框，确保输入框完全清空
                try:
                    # 使用JavaScript清空
                    self.driver.execute_script("arguments[0].value = '';", element)
                    # 使用clear方法清空
                    element.clear()
                    # 额外检查是否清空成功
                    current_value = element.get_attribute('value')
                    if current_value:
                        # 如果仍有值，使用键盘操作清空
                        from selenium.webdriver.common.keys import Keys
                        element.send_keys(Keys.CONTROL + "a")
                        element.send_keys(Keys.DELETE)
                except Exception as e:
                    print(f"清空输入框时出错: {e}")
                # 输入新文本
                element.send_keys(text)
            else:
                raise IndexError(f"索引{index}超出元素列表范围(0-{len(elements)-1})")
        return self
    
    def get_text(self, locator):
        """获取元素文本
        
        就像是阅读页面上的文字
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            str: 元素文本
        """
        with allure.step(f"获取元素文本: {locator}"):
            return self.find_element(locator).text
    
    def is_element_present(self, locator, timeout=5):
        """检查元素是否存在
        
        就像是确认页面上是否有某个按钮
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            timeout (int, optional): 等待超时时间（秒）。默认为5。
            
        Returns:
            bool: 如果元素存在则返回True，否则返回False
        """
        with allure.step(f"检查元素是否存在: {locator}"):
            try:
                WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator)
                )
                return True
            except TimeoutException:
                return False
    
    def wait_for_element(self, locator, timeout=10):
        """等待元素出现
        
        就像是耐心等待页面上的某个元素显示出来
        
        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)
            timeout (int, optional): 等待超时时间（秒）。默认为10。
            
        Returns:
            WebElement: 找到的元素
            
        Raises:
            TimeoutException: 如果在指定时间内元素未出现
        """
        with allure.step(f"等待元素出现: {locator}"):
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
    
    def sleep(self, seconds):
        """等待指定的秒数
        
        有时候我们需要等一下，就像是喝口水休息一下
        
        Args:
            seconds (int): 等待的秒数
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"等待{seconds}秒"):
            time.sleep(seconds)
        return self
    
    def take_screenshot(self, name=None):
        """截取屏幕截图
        
        就像是用相机拍下当前页面的样子
        
        Args:
            name (str, optional): 截图名称。默认为None，将使用时间戳作为名称。
            
        Returns:
            str: 截图保存路径
        """
        # 获取项目根目录的绝对路径
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        # 创建screenshots目录（如果不存在）
        screenshots_dir = os.path.join(project_root, 'screenshots')
        os.makedirs(screenshots_dir, exist_ok=True)
        
        # 获取当前日期，用于创建日期子目录
        today = datetime.now().strftime("%Y-%m-%d")
        date_dir = os.path.join(screenshots_dir, today)
        os.makedirs(date_dir, exist_ok=True)
        
        # 获取当前测试类名，用于创建子目录
        import inspect
        import sys
        test_class_name = None
        test_method_name = None
        
        # 遍历调用栈，查找测试类和测试方法
        for frame_record in inspect.stack():
            if frame_record.frame.f_locals.get('self') and 'test_' in frame_record.frame.f_code.co_name:
                test_instance = frame_record.frame.f_locals.get('self')
                test_class_name = test_instance.__class__.__name__
                test_method_name = frame_record.frame.f_code.co_name
                break
        
        # 如果找到测试类名，则创建对应的子目录
        if test_class_name:
            # 在日期目录下创建测试类目录
            test_class_dir = os.path.join(date_dir, test_class_name)
            os.makedirs(test_class_dir, exist_ok=True)
            
            # 如果找到测试方法名，则创建对应的子目录
            if test_method_name:
                test_screenshots_dir = os.path.join(test_class_dir, test_method_name)
                os.makedirs(test_screenshots_dir, exist_ok=True)
            else:
                test_screenshots_dir = test_class_dir
        else:
            # 如果没有找到测试类名，使用日期目录
            test_screenshots_dir = date_dir
        
        # 处理文件名，替换无效字符
        if name:
            # 替换Windows文件系统中不允许的字符
            name = name.replace('/', '_').replace('\\', '_').replace(':', '_')\
                .replace('*', '_').replace('?', '_').replace('"', '_')\
                .replace('<', '_').replace('>', '_').replace('|', '_')
        
        # 生成截图文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_name = f"{name}_{timestamp}.png" if name else f"screenshot_{timestamp}.png"
        screenshot_path = os.path.join(test_screenshots_dir, screenshot_name)
        
        # 保存截图
        with allure.step(f"截取屏幕截图: {screenshot_name}"):
            self.driver.save_screenshot(screenshot_path)
            
            # 获取当前URL，添加到Allure报告中
            current_url = self.driver.current_url
            
            # 创建更详细的截图描述
            screenshot_description = f"测试类: {test_class_name or '未知'} | 文件: {screenshot_name} | URL: {current_url}"
            
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name=screenshot_description,
                attachment_type=allure.attachment_type.PNG
            )
        
        return screenshot_path
    
    def hide_vconsole(self):
        """隐藏vConsole
        
        有时候调试工具会挡住我们的视线，这就像是把它收起来
        
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step("隐藏vConsole"):
            try:
                self.driver.execute_script("vConsole.hide()")
            except Exception as e:
                # 如果vConsole不存在，忽略错误
                pass
        return self
    
    def execute_script(self, script, *args):
        """执行JavaScript脚本
        
        有时候我们需要使用JavaScript的魔法来操作页面
        
        Args:
            script (str): 要执行的JavaScript脚本
            *args: 传递给脚本的参数
            
        Returns:
            Any: JavaScript脚本的返回值
        """
        with allure.step(f"执行JavaScript脚本: {script}"):
            return self.driver.execute_script(script, *args)
    
    def drag_element_to_target(self, target_locator, source_locator):
        """将源元素拖拽到目标元素位置
        
        就像是抓起一个元素，然后放到另一个元素的位置上
        
        Args:
            target_locator (tuple): 目标元素定位器，格式为(定位方式, 定位值)
            source_locator (tuple): 源元素定位器，格式为(定位方式, 定位值)
            
        Returns:
            BasePage: 当前页面对象，支持链式调用
        """
        with allure.step(f"将元素 {source_locator} 拖拽到元素 {target_locator} 的位置"):
            # 查找源元素和目标元素
            source_element = self.find_element(source_locator)
            target_element = self.find_element(target_locator)
            
            # 创建ActionChains对象
            actions = ActionChains(self.driver)
            
            # 执行拖拽操作
            actions.drag_and_drop(source_element, target_element).perform()
            
            # 添加短暂延迟，确保拖拽操作完成
            time.sleep(0.5)
            
        return self


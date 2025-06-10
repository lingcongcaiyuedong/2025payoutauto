# 🧪 测试基类 🧪
# 这个类是所有测试类的父类，包含了通用的测试设置和清理方法
# 就像是所有测试的"模板"，定义了测试应该有的基本功能

import pytest
import allure
from utils.driver_manager import DriverManager


class TestBase:
    """测试基类，所有测试类都继承这个类"""
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self, request):
        """测试前后的设置和清理
        
        这个方法会在每个测试方法执行前后自动运行
        就像是实验前的准备工作和实验后的清理工作
        
        Args:
            request: pytest的请求对象，包含了测试的信息
        """
        # 设置：创建WebDriver
        self.driver = DriverManager.init_driver()
        
        # 将driver传递给测试方法
        yield
        
        # 清理：关闭WebDriver
        DriverManager.quit_driver(self.driver)
    
    @allure.step("截取屏幕截图")
    def take_screenshot(self, name=None):
        """截取屏幕截图并添加到Allure报告
        
        就像是在实验过程中拍照记录，方便后续查看
        
        Args:
            name (str, optional): 截图名称。默认为None。
            
        Returns:
            str: 截图路径
        """
        from pages.base_page import BasePage
        base_page = BasePage(self.driver)
        screenshot_path = base_page.take_screenshot(name)
        
        # 将截图添加到Allure报告
        with open(screenshot_path, "rb") as file:
            allure.attach(
                file.read(),
                name=name or "截图",
                attachment_type=allure.attachment_type.PNG
            )
        
        return screenshot_path
        
    def execute_step(self, step_name, step_number, action_func, *args, **kwargs):
        """执行测试步骤并记录截图
        
        这个方法封装了测试步骤的标准流程：创建Allure步骤、执行操作、截取截图
        
        Args:
            step_name (str): 步骤名称
            step_number (int): 步骤序号
            action_func (callable): 要执行的操作函数
            *args: 传递给操作函数的位置参数
            **kwargs: 传递给操作函数的关键字参数
            
        Returns:
            Any: 操作函数的返回值
        """
        step_description = f"步骤{step_number}：{step_name}"
        screenshot_name = f"步骤{step_number}_{step_name}"
        
        with allure.step(step_description):
            # 执行操作
            result = action_func(*args, **kwargs)
            # 截图记录当前步骤
            self.take_screenshot(screenshot_name)
            
        return result
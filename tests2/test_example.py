# 🧪 示例测试文件 🧪
# 这个文件展示了如何使用execute_step方法进行测试
# 作为一个参考示例，展示了更复杂的测试场景

import allure
import pytest
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage

@allure.epic("示例测试")
@allure.feature("基础方法演示")
class TestExample(TestBase):
    """示例测试类，展示如何使用execute_step方法"""
    
    @allure.story("基本功能")
    @allure.title("测试execute_step方法的使用")
    @allure.severity(allure.severity_level.NORMAL)
    def test_execute_step_usage(self):
        """测试execute_step方法的使用
        
        测试步骤：
        1. 初始化页面
        2. 执行多个测试步骤
        3. 验证结果
        
        预期结果：
        - 每个步骤都有清晰的描述和截图
        - 测试执行过程更加标准化
        """
        with allure.step("初始化提现页面"):
            payout_page = PayoutPage(self.driver)
        
        # 使用execute_step方法执行一系列测试步骤
        self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
        self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=0)
        self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
        self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
        self.execute_step("输入金额", 5, payout_page.input_input_amount, index=0, amount=50)
        
        with allure.step("验证测试结果"):
            # 这里可以添加断言，验证操作是否成功
            # 例如：检查某个元素是否出现或消失
            pass
            
    @allure.story("高级功能")
    @allure.title("测试复杂场景")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complex_scenario(self):
        """测试复杂场景
        
        测试步骤：
        1. 初始化页面
        2. 执行多个相关联的测试步骤
        3. 验证多个结果
        
        预期结果：
        - 复杂场景下的测试步骤清晰可追踪
        - 每个步骤都有对应的截图记录
        """
        with allure.step("初始化提现页面"):
            payout_page = PayoutPage(self.driver)
        
        # 第一组操作
        with allure.step("执行第一组操作"):
            self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
            self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
        
        # 第二组操作
        with allure.step("执行第二组操作"):
            self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
            self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
            self.execute_step("输入金额", 5, payout_page.input_input_amount, index=0, amount=100)
        
        with allure.step("验证测试结果"):
            # 这里可以添加断言，验证操作是否成功
            # 例如：检查某个元素是否出现或消失
            pass
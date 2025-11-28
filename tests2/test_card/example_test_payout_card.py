# 💰 提现页面测试 💰
# 这个类包含了对提现页面的所有测试用例
# 就像是对提现页面功能的全面检查

import allure
import pytest
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage

# @allure.epic("提现功能")
# @allure.feature("提现页面")
# class TestPayout(TestBase):
#     """提现页面测试类，包含了对提现页面的所有测试用例"""
#
#     @allure.story("基本功能")
#     @allure.title("测试点击SVG盒子和按钮")
#     @allure.severity(allure.severity_level.CRITICAL)
    # def test_click_svg_box_and_button(self):
    #     """测试点击SVG盒子和按钮
    #
    #     测试步骤：
    #     1. 打开提现页面
    #     2. 点击SVG盒子
    #     3. 点击按钮文本
    #
    #     预期结果：
    #     - 页面正常响应，没有报错
    #     - 每个步骤都有对应的截图记录
    #     """
    #     with allure.step("初始化提现页面"):
    #         payout_page = PayoutPage(self.driver)
    #
    #     # 使用execute_step方法执行测试步骤
    #     self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
    #     self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=0)
    #     self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
    #
    #     with allure.step("验证测试结果"):
    #         # 这里可以添加断言，验证操作是否成功
    #         # 例如：检查某个元素是否出现或消失
    #         pass
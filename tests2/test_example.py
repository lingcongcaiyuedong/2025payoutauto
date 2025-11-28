# 🧪 示例测试文件 🧪
# 这个文件展示了如何使用execute_step方法进行测试
# 作为一个参考示例，展示了更复杂的测试场景

import allure
import pytest
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage

# @allure.epic("示例测试")
# @allure.feature("基础方法演示")
# class TestExample(TestBase):
#     """示例测试类，展示如何使用execute_step方法"""
#
#     @allure.story("基本功能")
#     @allure.title("测试execute_step方法的使用")
#     @allure.severity(allure.severity_level.NORMAL)
#     # def test_execute_step_usage(self):
#     #     """测试execute_step方法的使用
#     #
#     #     测试步骤：
#     #     1. 初始化页面
#     #     2. 执行多个测试步骤
#     #     3. 验证结果
#     #
#     #     预期结果：
#     #     - 每个步骤都有清晰的描述和截图
#     #     - 测试执行过程更加标准化
#     #     """
#     #     with allure.step("初始化提现页面"):
#     #         payout_page = PayoutPage(self.driver)
#     #
#     #     # 使用execute_step方法执行一系列测试步骤
#     #     self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
#     #     self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=0)
#     #     self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
#     #     self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
#     #     self.execute_step("输入金额", 5, payout_page.input_input_amount, index=0, amount=50)
#     #
#     #     with allure.step("验证测试结果"):
#     #         # 这里可以添加断言，验证操作是否成功
#     #         # 例如：检查某个元素是否出现或消失
#     #         pass
#
#     @allure.story("高级功能")
#     @allure.title("测试复杂场景")
#     @allure.severity(allure.severity_level.CRITICAL)
#     def test_complex_scenario(self):
#         """测试复杂场景
#
#         测试步骤：
#         1. 初始化页面
#         2. 执行多个相关联的测试步骤
#         3. 验证多个结果
#
#         预期结果：
#         - 复杂场景下的测试步骤清晰可追踪
#         - 每个步骤都有对应的截图记录
#         """
#         with allure.step("初始化提现页面"):
#             payout_page = PayoutPage(self.driver)
#
#         # 第一组操作
#         with allure.step("执行第一组操作"):
#             self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
#             self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
#
#         # 第二组操作
#         with allure.step("执行第二组操作"):
#             self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
#             self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
#             self.execute_step("输入金额", 5, payout_page.input_input_amount, index=0, amount=100)
#
#         with allure.step("执行第三组操作"):
#             self.execute_step("点击绑定账号框", 6, payout_page.click_input_amount, index=1)
#
#         with allure.step("验证测试结果"):
#             # 这里可以添加断言，验证操作是否成功
#             # 例如：检查某个元素是否出现或消失
#             a = payout_page.get_tips_text()
#             if a == 'Please fill in the required information to bind your withdrawal account':
#                 print("测试通过")
#                 pass
#             else:
#                 print("测试不通过")
#                 print(a)
#
#         def test_paypal_payment_flow(self):
#             """测试PayPal支付完整流程
#
#             测试步骤：
#             1. 打开支付页面
#             2. 填写支付信息
#             3. 填写个人信息
#             4. 填写地址信息
#             5. 提交并确认支付
#             6. 查看支付历史
#
#             预期结果：
#             - 支付流程顺利完成
#             - 每个步骤都有对应的截图记录
#             """
#             # 初始化页面
#             # with allure.step("初始化页面"):
#             #     self.driver.get("https://payout-h5-test.xtgpay.com/108/HemWBTCgZm3")
#             #     self.sleep(2)
#
#             # 第一组操作：填写支付信息
#             with allure.step("填写支付信息"):
#                 self.execute_step("点击开始按钮", 1, self.click_element, self.BUTTON)
#                 self.execute_step("输入支付金额", 2, self.input_text_to_element, self.FIELD_1_INPUT, "51")
#                 self.execute_step("点击进入下一步", 3, self.click_element, self.FIELD_2_INPUT)
#
#             # 第二组操作：填写个人信息
#             with allure.step("填写个人信息"):
#                 self.execute_step("输入邮箱", 4, self.input_text_to_element, self.FIELD_3_INPUT, "Cong0627001@test.com")
#                 self.execute_step("输入名字", 5, self.input_text_to_element, self.FIELD_4_INPUT, "Lico")
#                 self.execute_step("输入姓氏", 6, self.input_text_to_element, self.FIELD_5_INPUT, "Hugo")
#
#                 # 选择出生日期
#                 self.execute_step("点击出生日期选择框", 7, self.click_element, self.FIELD_6_INPUT)
#                 self.execute_step("选择出生日期", 8, self.click_element, self.STATE_OPTION)  # 简化日期选择
#                 self.execute_step("确认出生日期", 9, self.click_element, self.PICKER_CONFIRM)
#
#                 self.execute_step("输入电话号码", 10, self.input_text_to_element, self.FIELD_7_INPUT, "9147987057")
#
#             # 第三组操作：填写地址信息
#             with allure.step("填写地址信息"):
#                 self.execute_step("输入地址", 11, self.input_text_to_element, self.FIELD_8_INPUT, "1061 Deans Lane")
#                 self.execute_step("输入城市", 12, self.input_text_to_element, self.FIELD_9_INPUT, "New York")
#
#                 # 选择州
#                 self.execute_step("点击州选择框", 13, self.click_element, self.FIELD_10_INPUT)
#                 self.execute_step("选择州", 14, self.click_element, self.STATE_OPTION)  # 简化州选择
#                 self.execute_step("确认州选择", 15, self.click_element, self.PICKER_CONFIRM)
#
#                 self.execute_step("输入邮编", 16, self.input_text_to_element, self.FIELD_11_INPUT, "10011")
#
#             # 第四组操作：提交并确认支付
#             with allure.step("提交并确认支付"):
#                 self.execute_step("点击提交按钮", 17, self.click_element, self.SUBMIT_BUTTON)
#                 self.execute_step("点击确认按钮", 18, self.click_element, self.CONFIRM_BUTTON)
#
#             # 第五组操作：查看支付历史
#             with allure.step("查看支付历史"):
#                 self.execute_step("点击历史记录按钮", 19, self.click_element, self.HISTORY_BUTTON)
#                 self.execute_step("查看支付详情", 20, self.click_element, self.BADGE_WRAPPER)
#
#             with allure.step("验证测试结果"):
#                 # 这里可以添加断言，验证支付是否成功
#                 # 例如：检查是否存在支付成功的提示信息
#                 pass

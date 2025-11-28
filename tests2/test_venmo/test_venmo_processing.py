# 💰 Venmo提现测试 💰
# 这个文件实现了Venmo提现流程的自动化测试
# 基于Selenium IDE录制的脚本优化而来
import time

import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from get_h5_url import userid
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage
from utils.logger import TestLogger

@allure.epic("提现功能")
@allure.feature("Venmo提现")
class TestVenmoPayout(TestBase):
    """Venmo提现测试类，实现了Venmo提现流程的自动化测试"""
    @allure.story("提现流程")
    @allure.title("Venmo提现完整流程测试")
    @allure.severity(allure.severity_level.CRITICAL)
    @TestLogger.log_step("Venmo提现完整流程测试")
    def test_venmo_payout(self):
        """Venmo提现完整流程测试
        
        测试步骤：
        1. 初始化页面
        2. 填写提现金额
        3. 填写venmo账户信息
        4. 填写个人信息
        5. 填写地址信息
        6. 提交表单
        7. 查看提现历史
        
        预期结果：
        - 提现流程顺利完成
        - 每个步骤都有对应的截图记录
        """
        # 记录测试开始
        TestLogger.info(f"开始执行Venmo提现测试，用户ID: {userid}")
        
        # 初始化页面对象
        with allure.step("初始化提现页面"):
            TestLogger.info("初始化提现页面对象")
            payout_page = PayoutPage(self.driver)
            # 打开提现页面
            TestLogger.info("准备打开提现页面")
            self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
            TestLogger.info("提现页面已成功打开")
        
        # 第一组操作：点击按钮并填写金额
        with allure.step("填写提现金额"):
            TestLogger.info("开始填写提现金额")
            self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=3)
            TestLogger.debug("已点击SVG盒子，索引为3")
            
            # 点击主按钮
            TestLogger.info("准备点击主按钮")
            self.execute_step("点击主按钮", 3, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button")))
            TestLogger.debug("已点击主按钮")
            
            # 点击金额输入框并输入51
            amount = "51"
            TestLogger.info(f"准备输入提现金额: {amount}")
            self.execute_step("输入金额51", 4, lambda: payout_page.input_text((By.ID, "van-field-1-input"), amount))
            TestLogger.info(f"已成功输入提现金额: {amount}")
        
        # 第二组操作：填写Venmo账户信息
        with allure.step("填写Venmo账户信息"):
            TestLogger.info("开始填写Venmo账户信息")
            
            # 点击Venmo选项
            TestLogger.info("准备点击Venmo选项")
            self.execute_step("点击Venmo选项", 5, lambda: payout_page.click((By.ID, "van-field-2-input")))
            TestLogger.debug("已点击Venmo选项")
            
            # 填写Venmo账户信息
            venmo_account = "1"+userid+"8"
            TestLogger.info(f"准备填写Venmo账户: {venmo_account}")
            self.execute_step("填写Venmo账户信息", 6, lambda: payout_page.input_text((By.ID, "van-field-3-input"), venmo_account))
            TestLogger.info(f"已成功填写Venmo账户: {venmo_account}")


        # 第三组操作：填写个人信息
        with allure.step("填写个人信息"):
            TestLogger.info("开始填写个人信息")
            
            # 输入电话号码
            phone = "9147987057"
            TestLogger.info(f"准备输入电话号码: {phone}")
            self.execute_step("输入电话号码", 7, lambda: payout_page.input_text((By.ID, "van-field-4-input"), phone))
            TestLogger.debug(f"已输入电话号码: {phone}")
            
            # 输入email
            email = "Cong" + userid + "@test.com"
            TestLogger.info(f"准备输入邮箱: {email}")
            self.execute_step("输入email", 8, lambda: payout_page.input_text((By.ID, "van-field-5-input"), email))
            TestLogger.debug(f"已输入邮箱: {email}")

            # 输入名字
            first_name = "Lico"
            TestLogger.info(f"准备输入名字: {first_name}")
            self.execute_step("输入名字", 9, lambda: payout_page.input_text((By.ID, "van-field-6-input"), first_name))
            TestLogger.debug(f"已输入名字: {first_name}")
            
            # 输入姓氏
            last_name = "Hugo"
            TestLogger.info(f"准备输入姓氏: {last_name}")
            self.execute_step("输入姓氏", 10, lambda: payout_page.input_text((By.ID, "van-field-7-input"), last_name))
            TestLogger.debug(f"已输入姓氏: {last_name}")
            
            TestLogger.info("个人信息填写完成")




        
        # 第五组操作：提交表单
        with allure.step("提交表单"):
            TestLogger.info("开始提交表单")
            
            # 点击提交按钮
            TestLogger.info("准备点击提交按钮")
            self.execute_step("点击提交按钮", 11, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button--round")))
            TestLogger.debug("已点击提交按钮")
            
            # 确认提交
            TestLogger.info("等待8秒后确认提交")
            time.sleep(8)
            TestLogger.info("准备点击第一次确认按钮")
            self.execute_step("确认提交", 12, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn")))
            TestLogger.debug("已点击第一次确认按钮")
            time.sleep(3)

            TestLogger.info("准备点击第二次确认按钮")
            self.execute_step("确认提交", 13, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn:nth-child(1)")))
            TestLogger.debug("已点击第二次确认按钮")
            time.sleep(3)
            
            TestLogger.info("表单提交完成")
        
        # 第六组操作：查看提现历史
        # with allure.step("查看提现历史"):
        #     TestLogger.info("开始查看提现历史")
        #     time.sleep(3)
            
            # 点击历史记录图标
            # TestLogger.info("准备点击历史记录图标")
            # self.execute_step("点击历史记录图标", 14, lambda: payout_page.click((By.CSS_SELECTOR, ".top-icon-history")))
            # TestLogger.debug("已点击历史记录图标")
            #
            # TestLogger.info("准备获取订单ID")
            # order_id = self.execute_step("获取orderid", 15, lambda: payout_page.get_order_text((By.CSS_SELECTOR, ".order-id")))
            # TestLogger.info(f"成功获取订单ID: {order_id}")
            #
            # TestLogger.info("提现测试完成，所有步骤执行成功")




            # 点击通知图标
            # self.execute_step("点击通知图标", 16, lambda: payout_page.click((By.CSS_SELECTOR, ".van-badge__wrapper")))
            #
            # # 重新加载页面以刷新订单状态
            # self.execute_step("重新加载页面", 17, lambda: payout_page.reload_h5page())
            # time.sleep(40)  # 等待页面加载完成

            # 获取订单状态并进行断言
            # with allure.step("验证订单状态"):
            #     text_status = self.execute_step("获取订单状态", 18, lambda: payout_page.get_order_status((By.CSS_SELECTOR, ".blue > .text")))
            #     # 断言订单状态不是 "In Review"，如果是则测试失败
            #     assert text_status != "In Review", f"订单状态错误: {text_status}，期望状态不是 'In Review'"
            #     # 使用print替代logger
            #     print(f"订单状态验证成功: {text_status}")
            #     # 使用allure.attach记录信息
            #     allure.attach(f"订单状态验证成功: {text_status}", "订单状态信息", allure.attachment_type.TEXT)
        

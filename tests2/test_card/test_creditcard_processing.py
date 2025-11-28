# 💳 信用卡支付测试 💳
# 这个文件实现了信用卡支付流程的自动化测试
# 基于Selenium IDE录制的脚本优化而来
import time

import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from get_h5_url import userid
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage

@allure.epic("提现功能")
@allure.feature("信用卡提现")
class TestCreditCardPayout(TestBase):
    """信用卡支付测试类，实现了信用卡支付流程的自动化测试"""
    @allure.story("提现流程")
    @allure.title("信用卡提现完整流程测试")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_creditcard_payout(self):
        """信用卡支付完整流程测试
        
        测试步骤：
        1. 初始化页面
        2. 填写支付金额
        3. 填写信用卡信息
        4. 填写持卡人信息
        5. 填写账单地址
        6. 提交表单
        7. 查看支付历史
        
        预期结果：
        - 支付流程顺利完成
        - 每个步骤都有对应的截图记录
        """
        # 初始化页面对象
        with allure.step("初始化支付页面"):
            payout_page = PayoutPage(self.driver)
            self.clean_mongodb_card_data()
            # 打开支付页面
            self.execute_step("打开支付页面", 1, payout_page.open_payout_page)
        
        # 第一组操作：点击按钮并填写金额
        with allure.step("填写支付金额"):
            # 点击主按钮
            self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
            self.execute_step("点击主按钮", 2, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button")))
                    # 点击金额输入框并输入52
            self.execute_step("输入金额52", 3, lambda: payout_page.input_text((By.ID, "van-field-1-input"), "52.66"))
        
        # 第二组操作：选择信用卡并填写卡信息
        with allure.step("填写信用卡信息"):
            # 点击信用卡选项
            self.execute_step("点击信用卡选项", 4, lambda: payout_page.click((By.ID, "van-field-2-input")))
            # 输入信用卡号
            self.execute_step("输入信用卡号", 5, lambda: payout_page.input_text((By.ID, "van-field-3-input"), "4242 4242 4242 4242"))
            # 选择有效期
            self.execute_step("点击有效期输入框", 6, lambda: payout_page.click((By.ID, "van-field-4-input")))
            self.execute_step("选择月份", 7, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(2) .van-picker-column__item:nth-child(3)")))
            self.execute_step("选择年份", 8, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(1) .van-picker-column__item:nth-child(7)")))
            self.execute_step("确认有效期选择", 9, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker__confirm")))
        
        # 第三组操作：填写持卡人信息
        with allure.step("填写持卡人信息"):
            # 输入名字
            self.execute_step("输入名字", 10, lambda: payout_page.input_text((By.ID, "van-field-5-input"), "Lico"))
            # 输入姓氏
            self.execute_step("输入姓氏", 11, lambda: payout_page.input_text((By.ID, "van-field-6-input"), "Hugo"))
            # 选择生日日期
            self.execute_step("点击生日输入框", 12, lambda: payout_page.click((By.ID, "van-field-7-input")))
            self.execute_step("选择生日年份", 13, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(1) .van-picker-column__item:nth-child(3) > .van-ellipsis")))
            self.execute_step("选择生日月份", 14, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(2) .van-picker-column__item:nth-child(3) > .van-ellipsis")))
            self.execute_step("确认生日选择", 15, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker__confirm")))
            # 输入邮箱
            self.execute_step("输入邮箱", 16, lambda: payout_page.input_text((By.ID, "van-field-8-input"), "Cong"+userid+"@test.com"))
            # 输入电话号码
            self.execute_step("输入电话号码", 17, lambda: payout_page.input_text((By.ID, "van-field-9-input"), "7142094281"))
        
        # 第四组操作：填写账单地址
        with allure.step("填写账单地址"):
            # 输入地址
            self.execute_step("输入地址", 18, lambda: payout_page.input_text((By.ID, "van-field-10-input"), "1933 Deans street"))
            # 输入城市
            self.execute_step("输入城市", 19, lambda: payout_page.input_text((By.ID, "van-field-11-input"), "New York"))
            # 选择州/省
            self.execute_step("点击州/省输入框", 20, lambda: payout_page.click((By.ID, "van-field-12-input")))
            self.execute_step("选择州/省", 21, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column__item:nth-child(2) > .van-ellipsis")))
            self.execute_step("确认州/省选择", 22, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker__confirm")))
            # 输入邮编
            self.execute_step("输入邮编", 23, lambda: payout_page.input_text((By.ID, "van-field-13-input"), "10011"))
        
        # 第五组操作：提交表单
        with allure.step("提交表单"):
            # 点击提交按钮
            self.execute_step("点击提交绑定按钮", 24, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button--round")))
            # 确认提交
            time.sleep(8)
            self.execute_step("确认提交", 25, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn")))
            time.sleep(3)

            self.execute_step("再次确认提交", 26, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn:nth-child(1)")))
            time.sleep(3)
        
        # 第六组操作：查看支付历史
        # with allure.step("查看支付历史"):
        #     time.sleep(3)
        #     # 点击历史记录图标
        #     self.execute_step("点击历史记录图标", 27, lambda: payout_page.click((By.CSS_SELECTOR, ".top-icon-history > img")))
        #     self.execute_step("获取orderid", 28, lambda: payout_page.get_order_text((By.CSS_SELECTOR, ".order-id")))
        #     # 点击通知图标
        #     self.execute_step("点击通知图标", 29, lambda: payout_page.click((By.CSS_SELECTOR, ".van-badge__wrapper")))
        #
        #     # 重新加载页面以刷新订单状态
        #     self.execute_step("重新加载页面", 30, lambda: payout_page.reload_h5page())
        #     time.sleep(40)  # 等待页面加载完成
        #
        #     # 获取订单状态并进行断言
        #     with allure.step("验证订单状态"):
        #         text_status = self.execute_step("获取订单状态", 31, lambda: payout_page.get_order_status((By.CSS_SELECTOR, ".blue > .text")))
        #         # 断言订单状态不是 "In Review"，如果是则测试失败
        #         assert text_status != "In Review", f"订单状态错误: {text_status}，期望状态不是 'In Review'"
        #         # 使用print记录信息
        #         print(f"订单状态验证成功: {text_status}")
        #         # 使用allure.attach记录信息
        #         allure.attach(f"订单状态验证成功: {text_status}", "订单状态信息", allure.attachment_type.TEXT)
        

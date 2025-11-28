# 💰 PayPal提现测试 💰
# 这个文件实现了PayPal提现流程的自动化测试
# 基于Selenium IDE录制的脚本优化而来
import time

import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from get_h5_url import userid
from tests2.test_base import TestBase
from pages.payout_page import PayoutPage

BIND_INFO2 = ['Cong','Hugo','7143546287','2836 Street','New York','10001']
BIND_INFO=['Wang','Lin','64276384551','7310 East Chester Heights Circle','Anchorage','99504']


@allure.epic("提现功能")
@allure.feature("PayPal提现")
class TestPaypalPayout(TestBase):
    """PayPal提现测试类，实现了PayPal提现流程的自动化测试"""
    @allure.story("提现流程")
    @allure.title("PayPal提现完整流程测试")
    @allure.severity(allure.severity_level.CRITICAL)





    def test_paypal_payoutto(self):
        """PayPal提现完整流程测试
        
        测试步骤：
        1. 初始化页面
        2. 填写提现金额
        3. 填写PayPal账户信息
        4. 填写个人信息
        5. 填写地址信息
        6. 提交表单
        7. 查看提现历史
       - 提现流程顺利完成
        - 每个步骤都有对应的截图记
        """
        # 初始化页面对象
        with allure.step("初始化提现页面"):
            payout_page = PayoutPage(self.driver)
            # 打开提现页面
            self.execute_step("打开提现页面", 1, payout_page.open_payout_page)


        
        # 第一组操作：点击按钮并填写金额
        with allure.step("填写提现金额"):
            # 点击主按钮
            self.execute_step("点击主按钮", 2, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button")))
            # 点击金额输入框并输入51
            self.execute_step("输入金额51", 3, lambda: payout_page.input_text((By.ID, "van-field-1-input"), "30"))
        
        # 第二组操作：填写PayPal账户信息
        with allure.step("填写PayPal账户信息"):
            # 点击PayPal账号选项
            self.execute_step("点击PayPal选项", 4, lambda: payout_page.click((By.ID, "van-field-2-input")))
            # 输入PayPal邮箱
            self.execute_step("输入PayPal邮箱", 5, lambda: payout_page.input_text((By.ID, "van-field-4-input"), "LIU0"+userid+"@gmail.com"))
            #点击confirm保存PayPal账号
            self.execute_step("点击确定", 6, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button--round")))

        # 第三组操作：填写个人信息
        with allure.step("填写个人信息"):
            # 点击用户信息输入打开弹窗
            self.execute_step("点击用户信息输入", 4, lambda: payout_page.click((By.ID, "van-field-3-input")))
            # 输入名字
            self.execute_step("输入名字", 6, lambda: payout_page.input_text((By.ID, "van-field-5-input"), BIND_INFO2[0]))
            # 输入姓氏
            self.execute_step("输入姓氏", 7, lambda: payout_page.input_text((By.ID, "van-field-6-input"), BIND_INFO2[1]))
            # 选择生日日期
            self.execute_step("点击生日输入框", 8, lambda: payout_page.click((By.ID, "van-field-7-input")))
            self.execute_step("选择生日年份", 9, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(2) .van-picker-column__item:nth-child(5) > .van-ellipsis")))
            self.execute_step("选择生日月份", 10, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column:nth-child(1) .van-picker-column__item:nth-child(30) > .van-ellipsis")))
            self.execute_step("确认生日选择", 11, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker__confirm")))
            # 输入电话号码
            self.execute_step("输入电话号码", 12, lambda: payout_page.input_text((By.ID, "van-field-8-input"), BIND_INFO2[2]))
            """9147987057"""
        
        # 第四组操作：填写地址信息
        with allure.step("填写地址信息"):
            # 输入地址
            self.execute_step("输入地址", 13, lambda: payout_page.input_text((By.ID, "van-field-9-input"),  BIND_INFO2[3]))
            # 输入城市
            self.execute_step("输入城市", 14, lambda: payout_page.input_text((By.ID, "van-field-10-input"), BIND_INFO2[4]))
            # 选择州/省
            self.execute_step("点击州/省输入框", 15, lambda: payout_page.click((By.ID, "van-field-11-input")))
            self.execute_step("选择州/省", 16, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker-column__item:nth-child(2)")))
            self.execute_step("确认州/省选择", 17, lambda: payout_page.click((By.CSS_SELECTOR, ".van-picker__confirm")))
            # 输入邮编
            self.execute_step("输入邮编", 18, lambda: payout_page.input_text((By.ID, "van-field-12-input"), BIND_INFO2[5]))
        
        # 第五组操作：提交表单x
        with allure.step("提交表单"):
            # 点击提交按钮
            self.execute_step("点击提交按钮", 19, lambda: payout_page.click((By.CSS_SELECTOR, ".van-button--round")))
            # 确认提交
            self.execute_step("确认提交", 20, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn")))
            time.sleep(3)

            self.execute_step("确认提交", 21, lambda: payout_page.click((By.CSS_SELECTOR, ".submit-btn:nth-child(1)")))
            time.sleep(5)
        



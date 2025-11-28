# 💰 支付页面类 💰
# 这个类封装了支付页面的所有操作
# 就像是把支付页面上的所有按钮和输入框都整理好，方便测试使用
import time
from config.audit import send_audit_request
import requests
import allure
import json
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class PayoutPage(BasePage):
    """支付页面类，封装了支付页面的所有操作"""
    
    # 页面元素定位器
    SVG_BOX = (By.CLASS_NAME, "svg_box")
    BUTTON_TEXT = (By.CLASS_NAME, "van-button__text")
    # BUTTON_TEXT = (By.CSS_SELECTOR, 'p[id="5462"]')
    # BUTTON_TEXT = (By.XPATH, '//svg[@class="icon"]/p[@id="5462"]')
    # BUTTON_TEXT = (By.CSS_SELECTOR, 'svg.icon p[id="5462"]')
    INPUT_TEXT = (By.CLASS_NAME, "van-field__control")
    TIP_TEXT = (By.CLASS_NAME, "tip")

    def __init__(self, driver):
        """初始化支付页面
        
        Args:
            driver (WebDriver): WebDriver实例
        """
        super().__init__(driver)
        # 页面URL路径，将与BASE_URL拼接
        self.order_id = None
        self.page_path = "103/zMuzMj8QXpc"

    
    def open_payout_page(self):
        """打开支付页面
        
        就像是在浏览器中输入支付页面的网址
        
        Returns:
            PayoutPage: 当前页面对象，支持链式调用
        """
        with allure.step("打开支付页面"):
            self.open(self.page_path)
            # 等待页面加载完成
            self.sleep(3)
            # 隐藏vConsole
            # self.hide_vconsole()
            return self
    
    def click_svg_box(self, index=1):
        """点击SVG盒子
        
        这是对原生点击的封装，使用JavaScript点击SVG盒子元素
        
        Args:
            index (int, optional): 要点击的SVG盒子的索引。默认为1。
            
        Returns:
            PayoutPage: 当前页面对象，支持链式调用
        """
        with allure.step(f"点击第{index}个SVG盒子"):
            self.js_click_by_index(self.SVG_BOX, index)
            # 等待操作响应
            self.sleep(2)
        return self
    
    def click_button_text(self):
        """点击按钮文本
        
        这是对原生点击的封装，使用JavaScript点击按钮文本元素
        
        Returns:
            PayoutPage: 当前页面对象，支持链式调用
        """
        with allure.step("点击按钮文本"):
            self.js_click(self.BUTTON_TEXT)
            # 等待操作响应
            self.sleep(2)
        return self

    def input_input_amount(self, index=0, amount=20):
        """在输入金额框中输入文本

        这是对输入文本的封装，在指定索引的输入框中输入金额

        Args:
            index (int, optional): 要输入的输入框的索引。默认为0。
            text (int, optional): 要输入的金额。默认为20。

        Returns:
            PayoutPage: 当前页面对象，支持链式调用
        """
        with allure.step(f"在第{index}个输入框中输入{amount}"):
            self.inputs_text(self.INPUT_TEXT, index, amount)
            # 等待操作响应
            self.sleep(2)
        return self

    def click_input_amount(self, index=0):
        """点击输入金额框

        这是对原生点击的封装，使用JavaScript点击输入金额框元素

        Args:
            index (int, optional): 要点击的输入框的索引。默认为0。

        Returns:
            PayoutPage: 当前页面对象，支持链式调用
        """
        with allure.step(f"点击第{index}个输入金额框"):
            self.js_click_by_index(self.INPUT_TEXT, index)
            # 等待操作响应
            self.sleep(2)
        return self

    def get_tips_text(self,index=0):
        """获取元素文本

        就像是阅读页面上的文字

        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)

        Returns:
            str: 元素文本
        """
        with allure.step(f"获取元素文本: {self.TIP_TEXT}"):
            return self.find_elements(self.TIP_TEXT)[0].text

    def get_order_text(self, locator):
        """获取元素文本

        就像是阅读页面上的文字

        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)

        Returns:
            str: 元素文本
        """
        with allure.step(f"获取元素文本: {locator}"):
            self.text_redits = self.find_element(locator).text
            print(self.text_redits)
            self.order_id = self.text_redits.split(' ')[1]
            print(self.order_id)
            send_audit_request(orderid=self.order_id, disable_proxy=True)
            return self

    def get_order_text_use(self, locator):
        """获取元素文本

        就像是阅读页面上的文字

        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)

        Returns:
            str: 元素文本
        """
        with allure.step(f"获取元素文本: {locator}"):
            self.text_redits = self.find_element(locator).text
            print(self.text_redits)
            self.order_id = self.text_redits.split(' ')[1]
            print(self.order_id)
            send_audit_request(orderid=self.order_id, disable_proxy=True)
            return self


    def get_order_status(self, locator):
        """获取元素文本

        就像是阅读页面上的文字

        Args:
            locator (tuple): 元素定位器，格式为(定位方式, 定位值)

        Returns:
            str: 元素文本
        """
        with allure.step(f"获取元素文本: {locator}"):
            self.text_status = self.find_element(locator).text
            print("这是text_status")
            print(self.text_status)
            return self.text_status



    def reload_h5page(self):
        self.execute_script("location.reload();")
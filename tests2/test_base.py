# 🧪 测试基类 🧪
# 这个类是所有测试类的父类，包含了通用的测试设置和清理方法
# 就像是所有测试的"模板"，定义了测试应该有的基本功能

import pytest
import allure
import time
from pymongo import MongoClient
from utils.driver_manager import DriverManager


class TestBase:
    """测试基类，所有测试类都继承这个类"""
    
    def clean_mongodb_data(self, unique_id="Cong0627001@test.com", auto_confirm=True):
        """清理MongoDB中的测试数据
        
        在测试开始前自动清理MongoDB中的测试数据，避免测试数据残留影响测试结果
        
        Args:
            unique_id (str): 要清理的记录的唯一标识符，默认为"Cong0627001@test.com"
            auto_confirm (bool): 是否自动确认删除，默认为True
            
        Returns:
            bool: 清理操作是否成功
        """
        with allure.step(f"清理MongoDB测试数据: {unique_id}"):
            try:
                # 连接MongoDB
                client = MongoClient(
                    host="47.251.5.96",  # 主机地址
                    port=27017,         # 端口
                    username="root",     # 用户名
                    password="6r7Jb0LIMvTN5yuxVvTX",  # 密码
                    authSource="admin"  # 验证数据库
                )
                
                # 选择数据库和集合
                db = client['snail_xtg_payout']
                collection = db['h5_payout_user_bind_data']
                
                # 查询条件
                query = {"uniqueId": unique_id}
                
                # 查询数据是否存在
                existing_data = collection.find_one(query)
                
                if existing_data:
                    allure.attach(
                        str(existing_data).encode('utf-8'),
                        name="找到的MongoDB记录",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    
                    # 如果设置了自动确认或用户确认删除
                    if auto_confirm:
                        # 执行删除操作
                        result = collection.delete_many(query)
                        allure.attach(
                            f"成功删除 {result.deleted_count} 条记录".encode('utf-8'),
                            name="MongoDB清理结果",
                            attachment_type=allure.attachment_type.TEXT
                        )
                        print(f"成功删除 {result.deleted_count} 条记录")
                    else:
                        # 请求用户确认
                        confirm = input("是否继续删除? (y/n): ").strip().lower()
                        if confirm == 'y':
                            result = collection.delete_many(query)
                            print(f"成功删除 {result.deleted_count} 条记录")
                        else:
                            print("已取消删除操作")
                            return False
                else:
                    allure.attach(
                        "未找到匹配的记录，无需删除".encode('utf-8'),
                        name="MongoDB清理结果",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    print("未找到匹配的记录，无需删除")
                
                # 关闭连接
                client.close()
                print("已关闭MongoDB连接")
                return True
                
            except Exception as e:
                error_message = f"MongoDB操作失败: {e}"
                allure.attach(
                    error_message.encode('utf-8'),
                    name="MongoDB清理错误",
                    attachment_type=allure.attachment_type.TEXT
                )
                print(error_message)
                return False
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self, request):
        """测试前后的设置和清理
        
        这个方法会在每个测试方法执行前后自动运行
        就像是实验前的准备工作和实验后的清理工作
        
        Args:
            request: pytest的请求对象，包含了测试的信息
        """
        # 清理MongoDB中的测试数据
        # self.clean_mongodb_data()
        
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
        import inspect
        
        # 获取当前测试方法名称
        current_test_method = inspect.currentframe().f_back.f_code.co_name
        
        # 如果没有提供名称，使用测试方法名称
        if name is None:
            name = current_test_method
        else:
            # 如果提供了名称，将测试方法名称添加为前缀
            name = f"{current_test_method}_{name}"
        
        from pages.base_page import BasePage
        base_page = BasePage(self.driver)
        screenshot_path = base_page.take_screenshot(name)
        
        # 将截图添加到Allure报告
        with open(screenshot_path, "rb") as file:
            allure.attach(
                file.read(),
                name=name,
                attachment_type=allure.attachment_type.PNG
            )
        
        return screenshot_path
        
    def execute_step(self, step_name, step_number, action_func, *args, **kwargs):
        """执行测试步骤并记录截图
        
        这个方法封装了测试步骤的标准流程：创建Allure步骤、执行操作、等待页面响应、截取截图
        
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
            # 等待2秒作为缓冲时间，确保页面元素加载完成
            time.sleep(1)

            # 截图记录当前步骤
            self.take_screenshot(screenshot_name)
            # time.sleep(2)
            
        return result
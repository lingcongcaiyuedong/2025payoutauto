# 🧪 测试基类 🧪
# 这个类是所有测试类的父类，包含了通用的测试设置和清理方法
# 就像是所有测试的"模板"，定义了测试应该有的基本功能

import pytest
import allure
import time
import inspect
from pymongo import MongoClient
from utils.driver_manager import DriverManager
from utils.logger import TestLogger


class TestBase:
    """测试基类，所有测试类都继承这个类"""
    
    def clean_mongodb_card_data(self, unique_id="4242", auto_confirm=True):
        """清理MongoDB中的测试数据
        
        在测试开始前自动清理MongoDB中的测试数据，避免测试数据残留影响测试结果
        
        Args:
            unique_id (str): 要清理的记录的唯一标识符，默认为"Cong0627001@test.com"
            auto_confirm (bool): 是否自动确认删除，默认为True
            
        Returns:
            bool: 清理操作是否成功
        """
        with allure.step(f"清理MongoDB测试数据: {unique_id}"):
            TestLogger.info(f"开始清理MongoDB测试数据: {unique_id}")
            try:
                # 连接MongoDB
                TestLogger.info("正在连接MongoDB...")
                client = MongoClient(
                    host="47.251.5.96",  # 主机地址
                    port=27017,         # 端口
                    username="root",     # 用户名
                    password="6r7Jb0LIMvTN5yuxVvTX",  # 密码
                    authSource="admin"  # 验证数据库
                )
                TestLogger.info("MongoDB连接成功")
                
                # 选择数据库和集合
                db = client['snail_xtg_payout']
                collection = db['h5_payout_user_bind_data']
                TestLogger.info(f"已选择数据库: snail_xtg_payout, 集合: h5_payout_user_bind_data")
                
                # 查询条件
                # query = {"uniqueId": unique_id}
                query = {"uniqueId": {"$regex": unique_id}, "productId": 9021}
                TestLogger.info(f"查询条件: {query}")
                
                # 查询数据是否存在
                TestLogger.info("正在查询数据...")
                existing_data = collection.find_one(query)
                
                if existing_data:
                    TestLogger.info(f"找到匹配的记录: {existing_data}")
                    allure.attach(
                        str(existing_data).encode('utf-8'),
                        name="找到的MongoDB记录",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    
                    # 如果设置了自动确认或用户确认删除
                    if auto_confirm:
                        # 执行删除操作
                        TestLogger.info("执行自动删除操作...")
                        result = collection.delete_many(query)
                        delete_message = f"成功删除 {result.deleted_count} 条记录"
                        TestLogger.info(delete_message)
                        
                        allure.attach(
                            delete_message.encode('utf-8'),
                            name="MongoDB清理结果",
                            attachment_type=allure.attachment_type.TEXT
                        )
                    else:
                        # 请求用户确认
                        TestLogger.info("请求用户确认删除...")
                        confirm = input("是否继续删除? (y/n): ").strip().lower()
                        if confirm == 'y':
                            result = collection.delete_many(query)
                            delete_message = f"成功删除 {result.deleted_count} 条记录"
                            TestLogger.info(delete_message)
                        else:
                            cancel_message = "已取消删除操作"
                            TestLogger.info(cancel_message)
                            return False
                else:
                    no_data_message = "未找到匹配的记录，无需删除"
                    TestLogger.info(no_data_message)
                    allure.attach(
                        no_data_message.encode('utf-8'),
                        name="MongoDB清理结果",
                        attachment_type=allure.attachment_type.TEXT
                    )
                
                # 关闭连接
                client.close()
                TestLogger.info("已关闭MongoDB连接")
                return True
                
            except Exception as e:
                error_message = f"MongoDB操作失败: {e}"
                TestLogger.error(error_message)
                TestLogger.error(f"异常详情: {str(e)}")
                
                allure.attach(
                    error_message.encode('utf-8'),
                    name="MongoDB清理错误",
                    attachment_type=allure.attachment_type.TEXT
                )
                return False

    def clean_mongodb_ach_data(self, unique_id="2024", auto_confirm=True):
        """清理MongoDB中的测试数据

        在测试开始前自动清理MongoDB中的测试数据，避免测试数据残留影响测试结果

        Args:
            unique_id (str): 要清理的记录的唯一标识符，默认为"Cong0627001@test.com"
            auto_confirm (bool): 是否自动确认删除，默认为True

        Returns:
            bool: 清理操作是否成功
        """
        with allure.step(f"清理MongoDB测试数据: {unique_id}"):
            TestLogger.info(f"开始清理MongoDB测试数据: {unique_id}")
            try:
                # 连接MongoDB
                TestLogger.info("正在连接MongoDB...")
                client = MongoClient(
                    host="47.251.5.96",  # 主机地址
                    port=27017,  # 端口
                    username="root",  # 用户名
                    password="6r7Jb0LIMvTN5yuxVvTX",  # 密码
                    authSource="admin"  # 验证数据库
                )
                TestLogger.info("MongoDB连接成功")

                # 选择数据库和集合
                db = client['snail_xtg_payout']
                collection = db['h5_payout_user_bind_data']
                TestLogger.info(f"已选择数据库: snail_xtg_payout, 集合: h5_payout_user_bind_data")

                # 查询条件
                # query = {"uniqueId": unique_id}
                query = {"uniqueId": {"$regex": unique_id}, "productId": 9021}
                TestLogger.info(f"查询条件: {query}")

                # 查询数据是否存在
                TestLogger.info("正在查询数据...")
                existing_data = collection.find_one(query)

                if existing_data:
                    TestLogger.info(f"找到匹配的记录: {existing_data}")
                    allure.attach(
                        str(existing_data).encode('utf-8'),
                        name="找到的MongoDB记录",
                        attachment_type=allure.attachment_type.TEXT
                    )

                    # 如果设置了自动确认或用户确认删除
                    if auto_confirm:
                        # 执行删除操作
                        TestLogger.info("执行自动删除操作...")
                        result = collection.delete_many(query)
                        delete_message = f"成功删除 {result.deleted_count} 条记录"
                        TestLogger.info(delete_message)

                        allure.attach(
                            delete_message.encode('utf-8'),
                            name="MongoDB清理结果",
                            attachment_type=allure.attachment_type.TEXT
                        )
                    else:
                        # 请求用户确认
                        TestLogger.info("请求用户确认删除...")
                        confirm = input("是否继续删除? (y/n): ").strip().lower()
                        if confirm == 'y':
                            result = collection.delete_many(query)
                            delete_message = f"成功删除 {result.deleted_count} 条记录"
                            TestLogger.info(delete_message)
                        else:
                            cancel_message = "已取消删除操作"
                            TestLogger.info(cancel_message)
                            return False
                else:
                    no_data_message = "未找到匹配的记录，无需删除"
                    TestLogger.info(no_data_message)
                    allure.attach(
                        no_data_message.encode('utf-8'),
                        name="MongoDB清理结果",
                        attachment_type=allure.attachment_type.TEXT
                    )

                # 关闭连接
                client.close()
                TestLogger.info("已关闭MongoDB连接")
                return True

            except Exception as e:
                error_message = f"MongoDB操作失败: {e}"
                TestLogger.error(error_message)
                TestLogger.error(f"异常详情: {str(e)}")

                allure.attach(
                    error_message.encode('utf-8'),
                    name="MongoDB清理错误",
                    attachment_type=allure.attachment_type.TEXT
                )
                return False
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self, request):
        """测试前后的设置和清理
        
        这个方法会在每个测试方法执行前后自动运行
        就像是实验前的准备工作和实验后的清理工作
        
        Args:
            request: pytest的请求对象，包含了测试的信息
        """
        # 获取当前测试方法名称和类名
        test_name = request.node.name
        test_class = request.node.cls.__name__ if request.node.cls else "未知类"
        
        # 初始化日志记录器
        TestLogger.setup_logger(log_level='info', log_to_console=True, log_to_file=True)
        TestLogger.info(f"开始执行测试: {test_class}.{test_name}")
        
        # 清理MongoDB中的测试数据
        # self.clean_mongodb_data()
        
        # 设置：创建WebDriver
        TestLogger.info("初始化WebDriver")
        self.driver = DriverManager.init_driver()
        TestLogger.info("WebDriver初始化完成")
        
        # 将driver传递给测试方法
        yield
        
        # 清理：关闭WebDriver
        TestLogger.info("关闭WebDriver")
        DriverManager.quit_driver(self.driver)
        
        # 保存日志到文件并添加到Allure报告
        log_file = TestLogger.save_logs_to_file()
        TestLogger.info(f"测试执行完成: {test_class}.{test_name}")
        TestLogger.info(f"日志已保存到: {log_file}")
        
        # 添加日志文件到Allure报告
        with open(log_file, "r", encoding="utf-8") as f:
            allure.attach(
                f.read(),
                name=f"测试日志: {test_class}.{test_name}",
                attachment_type=allure.attachment_type.TEXT
            )
    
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
        
        # 记录截图开始
        TestLogger.debug(f"开始截图: {name}")
        
        from pages.base_page import BasePage
        base_page = BasePage(self.driver)
        
        try:
            # 执行截图
            screenshot_path = base_page.take_screenshot(name)
            TestLogger.debug(f"截图成功: {screenshot_path}")
            
            # 将截图添加到Allure报告
            with open(screenshot_path, "rb") as file:
                allure.attach(
                    file.read(),
                    name=name,
                    attachment_type=allure.attachment_type.PNG
                )
            
            return screenshot_path
            
        except Exception as e:
            error_msg = f"截图失败: {name}, 错误: {str(e)}"
            TestLogger.error(error_msg)
            raise
        
    def execute_step(self, step_name, step_number, action_func, *args, **kwargs):
        """执行测试步骤并记录截图和日志
        
        这个方法封装了测试步骤的标准流程：创建Allure步骤、执行操作、等待页面响应、截取截图、记录日志
        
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
        
        # 获取当前测试方法和类名
        current_frame = inspect.currentframe().f_back
        test_method = current_frame.f_code.co_name
        test_class = current_frame.f_locals.get('self').__class__.__name__
        
        # 记录步骤开始日志
        TestLogger.info(f"[{test_class}.{test_method}] 开始执行 {step_description}")
        
        # 记录参数信息
        if args:
            TestLogger.debug(f"位置参数: {args}")
        if kwargs:
            TestLogger.debug(f"关键字参数: {kwargs}")
        
        with allure.step(step_description):
            try:
                # 执行操作前记录日志
                func_name = action_func.__name__ if hasattr(action_func, '__name__') else str(action_func)
                TestLogger.info(f"执行操作: {func_name}")
                
                # 执行操作
                start_time = time.time()
                result = action_func(*args, **kwargs)
                end_time = time.time()
                
                # 记录执行时间
                execution_time = end_time - start_time
                TestLogger.info(f"操作执行完成，耗时: {execution_time:.2f}秒")
                
                # 等待1秒作为缓冲时间，确保页面元素加载完成
                TestLogger.debug("等待页面响应...")
                time.sleep(1)
                
                # 截图记录当前步骤
                # screenshot_path = self.take_screenshot(screenshot_name)
                # TestLogger.info(f"截图已保存: {screenshot_path}")
                
                # 记录步骤成功完成
                TestLogger.info(f"步骤执行成功: {step_description}")
                
                return result
                
            except Exception as e:
                # 记录步骤执行失败
                error_msg = f"步骤执行失败: {step_description}, 错误: {str(e)}"
                TestLogger.error(error_msg)
                
                # 出错时也截图
                error_screenshot = f"错误_{screenshot_name}"
                # self.take_screenshot(error_screenshot)
                
                # 重新抛出异常
                raise
# 🚀 Web UI自动化测试框架

## 📖 项目介绍

这是一个基于Python 3.8 + Selenium 4 + Pytest + Allure的Web UI自动化测试框架，专为移动端H5页面测试设计。框架实现了页面对象模型（POM）设计模式，支持移动设备兼容模式测试，并能自动生成美观的测试报告。

就像是给测试工作配备了一个超级助手，它能帮你：
- 🤖 自动化重复的测试操作，解放你的双手
- 📱 模拟真实移动设备访问网页，无需真机
- 📊 生成漂亮的测试报告，一目了然
- 🧩 组织代码结构清晰，易于维护和扩展

## 🏗️ 项目结构

```
traeh5test/
├── .env                  # 环境变量配置文件
├── chromedriver.exe      # Chrome浏览器驱动程序
├── config/               # 配置文件目录
│   └── __init__.py       # 配置包初始化文件
├── pages/                # 页面对象目录
│   ├── base_page.py      # 基础页面类
│   └── payout_page.py    # 支付页面类
├── tests/                # 测试用例目录
│   ├── __init__.py       # 测试包初始化文件
│   └── test_base.py      # 测试基类
├── utils/                # 工具类目录
│   └── __init__.py       # 工具包初始化文件
├── myseld.py             # 简单示例脚本
├── readme.md             # 项目说明文档
└── requirements.txt      # 项目依赖包列表
```

## 🛠️ 框架核心组件

### 1. 页面对象模型 (POM)

框架采用POM设计模式，将页面元素和操作封装在独立的类中，使测试代码更加清晰和易于维护。

- **BasePage类**：所有页面类的父类，提供通用的页面操作方法，如元素查找、点击、输入等。
- **PayoutPage类**：特定页面的实现，封装了该页面特有的元素和操作。

就像是把网页上的每个按钮、输入框都做了标记，测试时直接说"点击登录按钮"就行，不用关心这个按钮在哪里、怎么找到它。

### 2. 高级日志系统

集成了强大的TestLogger日志系统，支持按测试用例分组记录日志、实时控制台输出（带颜色）、自动保存日志文件、导出HTML日志报告、记录步骤执行时间等功能，大幅提升测试调试和问题分析效率。

**BasePage类核心方法：**

```python
# 查找元素
def find_element(self, locator):
    with allure.step(f"查找元素: {locator}"):
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="元素未找到截图",
                attachment_type=allure.attachment_type.PNG
            )
            raise NoSuchElementException(f"元素未找到: {locator}")

# 点击元素
def click(self, locator):
    with allure.step(f"点击元素: {locator}"):
        element = self.find_element(locator)
        element.click()
    return self

# 使用JavaScript点击元素
def js_click(self, locator):
    with allure.step(f"使用JavaScript点击元素: {locator}"):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
    return self
```

**PayoutPage类示例：**

```python
class PayoutPage(BasePage):
    # 页面元素定位器
    SVG_BOX = (By.CLASS_NAME, "svg_box")
    BUTTON_TEXT = (By.CLASS_NAME, "van-button__text")
    
    def __init__(self, driver):
        super().__init__(driver)
        # 页面URL路径，将与BASE_URL拼接
        self.page_path = "103/Z3nsJgtTEE9"
    
    def open_payout_page(self):
        with allure.step("打开支付页面"):
            self.open(self.page_path)
            # 等待页面加载完成
            self.sleep(3)
            # 隐藏vConsole
            self.hide_vconsole()
            return self
```

### 2. 环境变量配置

框架使用.env文件管理环境变量，方便在不同环境中切换配置。

```
# 🌐 测试环境URL
BASE_URL=https://payout-h5-test.xtgpay.com

# 🕵️ 浏览器配置
BROWSER=chrome
HEADLESS=False  # True表示无头模式（看不见浏览器界面），False表示可以看见浏览器界面

# 📱 移动设备模拟配置
MOBILE_WIDTH=400
MOBILE_HEIGHT=800
MOBILE_PIXEL_RATIO=3.0
MOBILE_USER_AGENT=Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36

# ⏱️ 等待时间配置（秒）
IMPLICIT_WAIT=10
PAGE_LOAD_TIMEOUT=30
SCRIPT_TIMEOUT=30
```

### 3. 移动设备模拟

框架支持模拟移动设备访问网页，无需真实设备即可测试移动端页面。

```python
mobile_emulation = {
    "deviceMetrics": { "width": 400, "height": 800, "pixelRatio": 3.0 },
    "userAgent": "Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) ..."
}

options = webdriver.ChromeOptions()
options.add_experimental_option("mobileEmulation", mobile_emulation)
```

就像是给浏览器戴上了"变身眼镜"，让它以手机的视角看网页！

### 4. 测试报告生成

框架集成了Allure报告系统，能够生成美观、详细的测试报告，包含测试步骤、截图、日志等信息。

```python
# 在测试方法中添加Allure注解
@allure.feature("登录功能")
@allure.story("成功登录")
@allure.title("使用有效凭据登录")
def test_login_success(self):
    """测试使用有效凭据登录"""
    login_page = LoginPage(self.driver)
    login_page.login("test_user", "password123")
    
    # 添加截图到报告
    self.take_screenshot("登录成功")
```

### 5. 测试基类

框架提供了TestBase基类，所有测试类都继承自这个类，它负责测试前的准备工作和测试后的清理工作。

```python
class TestBase:
    """测试基类，所有测试类都继承这个类"""
    
    @pytest.fixture(autouse=True)
    def setup_teardown(self, request):
        """测试前后的设置和清理"""
        # 设置：创建WebDriver
        self.driver = DriverManager.init_driver()
        
        # 将driver传递给测试方法
        yield
        
        # 清理：关闭WebDriver
        DriverManager.quit_driver(self.driver)
```

## 🔧 安装与配置

### 前置条件

- Python 3.8 或更高版本
- Chrome浏览器
- ChromeDriver (与Chrome浏览器版本匹配)

### 安装步骤

1. **克隆项目**

   ```bash
   git clone <项目地址>
   cd traeh5test
   ```

2. **创建虚拟环境**

   ```bash
   python -m venv .venv
   # Windows激活虚拟环境
   .venv\Scripts\activate
   # Linux/Mac激活虚拟环境
   source .venv/bin/activate
   ```

3. **安装依赖**

   ```bash
   pip install -r requirements.txt
   ```

4. **配置环境变量**

   复制.env.example文件为.env，并根据需要修改配置。

### 依赖详解

项目依赖包括：

```
selenium==4.15.2       # Web自动化测试框架
pytest==7.4.3          # Python测试框架
pytest-html==4.1.1     # 生成HTML测试报告的插件
pytest-html-reporter==0.2.9  # 增强HTML报告的插件
allure-pytest==2.13.2  # Allure测试报告框架的pytest插件
webdriver-manager==4.0.1  # WebDriver管理工具
python-dotenv==1.0.0   # 环境变量管理工具
```

## 🚀 使用方法

### 创建页面对象

1. 在pages目录下创建新的页面类，继承BasePage类

```python
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # 定义页面元素定位器
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CLASS_NAME, "login-btn")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.page_path = "login"  # 页面路径
    
    def login(self, username, password):
        """执行登录操作"""
        self.open(self.page_path)
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self
```

### 使用日志系统

框架集成了强大的TestLogger日志系统，提供了丰富的日志功能，帮助开发人员更好地调试和分析测试过程。

#### 基本用法

```python
from utils.logger import TestLogger

# 记录不同级别的日志
TestLogger.debug("这是一条调试日志")
TestLogger.info("这是一条信息日志")
TestLogger.warning("这是一条警告日志")
TestLogger.error("这是一条错误日志")
TestLogger.critical("这是一条严重错误日志")

# 使用日志步骤装饰器
@TestLogger.log_step("登录操作")
def login(username, password):
    TestLogger.info(f"使用用户名 {username} 登录")
    # 登录操作代码
    TestLogger.info("登录成功")
```

#### 高级功能

1. **按测试用例分组记录日志**

   日志系统会自动识别当前测试用例，并将日志按测试用例分组存储，方便查看和分析。

2. **自动保存日志到文件**

   日志会自动保存到logs目录下，按日期和测试类名组织，文件名包含测试方法名和时间戳。

3. **导出HTML日志报告**

   ```python
   # 导出所有测试用例的日志为HTML报告
   html_path = TestLogger.export_all_logs_to_html()
   print(f"HTML日志报告路径: {html_path}")
   ```

4. **记录步骤执行时间**

   使用`@TestLogger.log_step`装饰器可以自动记录步骤的开始、结束和执行时间。

5. **集成Allure报告**

   日志会自动附加到Allure报告中，方便查看和分析。

#### 在测试用例中使用

```python
import pytest
import allure
from utils.logger import TestLogger
from pages.login_page import LoginPage
from tests.test_base import TestBase

@allure.feature("登录功能")
class TestLogin(TestBase):
    
    @allure.story("成功登录")
    @allure.title("使用有效凭据登录")
    @TestLogger.log_step("测试有效凭据登录")
    def test_login_success(self):
        """测试使用有效凭据登录"""
        TestLogger.info("开始登录测试")
        login_page = LoginPage(self.driver)
        
        # 执行登录操作
        TestLogger.info("执行登录操作")
        login_page.login("test_user", "password123")
        
        # 断言登录成功
        TestLogger.info("验证登录结果")
        assert "dashboard" in self.driver.current_url
        self.take_screenshot("登录成功")
        TestLogger.info("测试完成")
```

### 使用execute_step方法

框架提供了`execute_step`方法，用于标准化测试步骤的执行，自动处理Allure步骤记录、截图和异常处理。

#### 基本用法

```python
def execute_step(self, step_description, step_number, action_func, *args, **kwargs):
    """执行测试步骤并记录
    
    Args:
        step_description (str): 步骤描述
        step_number (int): 步骤序号
        action_func (callable): 要执行的操作函数
        *args: 传递给操作函数的位置参数
        **kwargs: 传递给操作函数的关键字参数
        
    Returns:
        任何操作函数返回的结果
    """
```

#### 使用示例

```python
# 初始化页面对象
payout_page = PayoutPage(self.driver)

# 使用execute_step执行测试步骤
self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
self.execute_step("输入金额", 3, payout_page.input_input_amount, index=0, amount=21)
```

#### 优势

1. **代码简洁性**：减少了重复代码，使测试用例更加简洁明了
2. **标准化**：统一了测试步骤的执行方式，提高了测试代码的一致性
3. **可维护性**：集中管理测试步骤的执行逻辑，便于后续维护和扩展
4. **可读性**：每个步骤都有清晰的描述和序号，提高了测试用例的可读性
5. **异常处理**：统一处理异常情况，自动截图记录错误状态

#### 高级用法

可以将相关的步骤组合在一起：

```python
# 第一组操作
with allure.step("执行第一组操作"):
    self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
    self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)

# 第二组操作
with allure.step("执行第二组操作"):
    self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
    self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
```

### 编写测试用例

1. 在tests目录下创建新的测试类，继承TestBase类

```python
import pytest
import allure
from pages.login_page import LoginPage
from tests.test_base import TestBase

@allure.feature("登录功能")
class TestLogin(TestBase):
    
    @allure.story("成功登录")
    @allure.title("使用有效凭据登录")
    def test_login_success(self):
        """测试使用有效凭据登录"""
        login_page = LoginPage(self.driver)
        
        # 使用execute_step执行测试步骤
        self.execute_step("打开登录页面", 1, login_page.open, login_page.page_path)
        self.execute_step("输入用户名", 2, login_page.input_text, login_page.USERNAME_INPUT, "test_user")
        self.execute_step("输入密码", 3, login_page.input_text, login_page.PASSWORD_INPUT, "password123")
        self.execute_step("点击登录按钮", 4, login_page.click, login_page.LOGIN_BUTTON)
        
        # 断言登录成功
        assert "dashboard" in self.driver.current_url
```

### 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_login.py

# 运行特定测试方法
pytest tests/test_login.py::TestLogin::test_login_success

# 生成Allure报告
pytest --alluredir=./reports
allure serve ./reports
```

### 常用命令行参数

```bash
# 显示详细输出
pytest -v

# 显示更详细的输出
pytest -vv

# 在第一个失败后停止
pytest -x

# 显示最慢的测试
pytest --durations=10

# 并行运行测试
pytest -n 4  # 使用4个进程

# 重新运行上次失败的测试
pytest --lf

# 运行匹配特定名称模式的测试
pytest -k "login"

# 运行标记为特定标签的测试
pytest -m "smoke"
```

## 📱 示例：myseld.py解析

这个文件展示了如何使用Selenium模拟移动设备打开网页并执行点击操作：

```python
# 设置移动设备模拟参数
mobile_emulation = {
    "deviceMetrics": { "width": 400, "height": 800, "pixelRatio": 3.0 },
    "userAgent": "Mozilla/5.0 (Linux; Android 8.0; Pixel 2 Build/OPD3.170816.012) ..."
}

# 配置Chrome选项
options = webdriver.ChromeOptions()
options.add_experimental_option("mobileEmulation", mobile_emulation)
driver = webdriver.Chrome(service=chrome_service, options=options)

# 打开网页
driver.get("https://payout-h5-test.xtgpay.com/103/Z3nsJgtTEE9")
time.sleep(3)

# 隐藏vConsole
driver.execute_script("vConsole.hide()")

# 自定义点击函数
def jsclick(driver, method, elementValme):
    if method == 'css':
        target_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, elementValme))
        )
        driver.execute_script("arguments[0].click();", target_element)

# 点击操作
jsclick(driver, 'css', "van-button__text")
```

## 🔍 调试技巧

### 1. 截图调试

当测试失败时，使用截图来查看失败时的页面状态：

```python
def take_screenshot(self, name=None):
    """截取屏幕截图"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    name = name or f"screenshot_{timestamp}"
    screenshot_path = f"./screenshots/{name}.png"
    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
    self.driver.save_screenshot(screenshot_path)
    return screenshot_path
```

### 2. 使用显式等待

不要使用固定的sleep时间，而是使用显式等待来等待元素出现：

```python
def wait_for_element(self, locator, timeout=10):
    """等待元素出现"""
    with allure.step(f"等待元素出现: {locator}"):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="等待超时截图",
                attachment_type=allure.attachment_type.PNG
            )
            raise TimeoutException(f"等待元素超时: {locator}")
```

### 3. 使用JavaScript执行器

当常规的Selenium方法无法工作时，可以使用JavaScript执行器：

```python
def execute_script(self, script, *args):
    """执行JavaScript脚本"""
    with allure.step(f"执行JavaScript: {script}"):
        return self.driver.execute_script(script, *args)
```

### 4. 常见问题解决方案

- **元素不可点击**：使用js_click方法代替普通的click方法
- **元素未找到**：检查定位器是否正确，或者增加等待时间
- **页面加载超时**：检查网络连接，或者增加页面加载超时时间
- **测试不稳定**：使用显式等待代替固定的sleep时间

## 🚀 框架扩展

### 1. 添加自定义等待条件

```python
from selenium.webdriver.support.expected_conditions import *

class element_has_css_class(object):
    """等待元素具有特定的CSS类"""
    
    def __init__(self, locator, css_class):
        self.locator = locator
        self.css_class = css_class
    
    def __call__(self, driver):
        element = driver.find_element(*self.locator)
        if self.css_class in element.get_attribute("class"):
            return element
        else:
            return False
```

### 2. 添加自定义断言

```python
def assert_element_text(self, locator, expected_text):
    """断言元素文本"""
    with allure.step(f"断言元素{locator}的文本为: {expected_text}"):
        actual_text = self.get_text(locator)
        assert actual_text == expected_text, f"元素文本不匹配。期望: {expected_text}, 实际: {actual_text}"
```

### 3. 添加自定义报告步骤

```python
def custom_step(self, step_name, description=None):
    """添加自定义步骤到报告"""
    with allure.step(step_name):
        if description:
            allure.attach(description, name="步骤描述", attachment_type=allure.attachment_type.TEXT)
```

## 🚀 性能优化建议

### 1. 使用无头模式

在CI/CD环境中，使用无头模式可以提高测试速度：

```python
options = webdriver.ChromeOptions()
options.add_argument("--headless")
```

### 2. 并行运行测试

使用pytest-xdist插件并行运行测试：

```bash
pip install pytest-xdist
pytest -n 4  # 使用4个进程
```

### 3. 减少不必要的等待

使用显式等待代替固定的sleep时间：

```python
# 不推荐
time.sleep(5)

# 推荐
WebDriverWait(driver, 5).until(EC.presence_of_element_located(locator))
```

### 4. 使用页面对象模型

将页面元素和操作封装在页面对象中，减少代码重复和维护成本。

### 5. 使用缓存

使用pytest的缓存功能，避免重复运行成功的测试：

```bash
pytest --lf  # 只运行上次失败的测试
pytest --ff  # 先运行上次失败的测试，再运行其他测试
```

## 📚 最佳实践

1. **保持测试独立**：每个测试应该独立运行，不依赖于其他测试的结果
2. **使用显式等待**：避免使用固定的sleep时间，使用显式等待来等待元素出现
3. **使用页面对象模型**：将页面元素和操作封装在页面对象中，减少代码重复
4. **添加有意义的断言**：每个测试应该有明确的断言，验证测试的预期结果
5. **使用有意义的测试名称**：测试名称应该清晰地描述测试的目的
6. **添加详细的文档**：为每个方法添加详细的文档字符串，说明方法的用途和参数
7. **使用配置文件**：使用配置文件管理环境变量，方便在不同环境中切换配置
8. **定期维护测试**：随着应用程序的变化，定期维护测试，确保测试仍然有效

## 🤝 贡献指南

1. Fork项目
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

## 📄 许可证

本项目采用MIT许可证 - 详情请参阅LICENSE文件

## 📞 联系方式

如有任何问题或建议，请联系项目维护者
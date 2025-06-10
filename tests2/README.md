# 测试框架改进文档

## 概述

本文档描述了测试框架的改进，主要是通过在`TestBase`类中添加`execute_step`方法，实现测试步骤的标准化和简化。

## 主要改进

### 1. 添加`execute_step`基础方法

在`TestBase`类中添加了`execute_step`方法，该方法封装了以下功能：

- Allure步骤记录
- 执行操作
- 自动截图
- 异常处理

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
    with allure.step(f"步骤{step_number}: {step_description}"):
        try:
            result = action_func(*args, **kwargs)
            self.take_screenshot(f"{step_number}_{step_description}")
            return result
        except Exception as e:
            self.take_screenshot(f"{step_number}_{step_description}_error")
            raise e
```

### 2. 测试用例重构

所有测试用例都已重构，使用`execute_step`方法替代原有的实现方式，主要变化：

- 从链式调用改为使用`execute_step`方法
- 每个步骤都有清晰的描述和序号
- 自动截图和异常处理

**改进前：**

```python
with allure.step("点击SVG盒子"):
    payout_page.click_svg_box(index=1)
    self.take_screenshot("click_svg_box")
```

**改进后：**

```python
self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
```

## 使用方法

### 基本用法

```python
# 初始化页面对象
payout_page = PayoutPage(self.driver)

# 使用execute_step执行测试步骤
self.execute_step("步骤描述", 步骤序号, 页面对象.方法名, 参数1, 参数2, ...)
```

### 示例

```python
# 初始化提现页面
payout_page = PayoutPage(self.driver)

# 使用execute_step方法执行测试步骤
self.execute_step("打开提现页面", 1, payout_page.open_payout_page)
self.execute_step("点击SVG盒子", 2, payout_page.click_svg_box, index=1)
self.execute_step("点击按钮文本", 3, payout_page.click_button_text)
self.execute_step("点击输入金额框", 4, payout_page.click_input_amount, index=0)
self.execute_step("输入金额", 5, payout_page.input_input_amount, index=0, amount=21)
```

### 高级用法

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

## 优势

1. **代码简洁性**：减少了重复代码，使测试用例更加简洁明了
2. **标准化**：统一了测试步骤的执行方式，提高了测试代码的一致性
3. **可维护性**：集中管理测试步骤的执行逻辑，便于后续维护和扩展
4. **可读性**：每个步骤都有清晰的描述和序号，提高了测试用例的可读性
5. **异常处理**：统一处理异常情况，自动截图记录错误状态

## 注意事项

1. 步骤序号应该从1开始，按照测试流程顺序递增
2. 步骤描述应该简洁明了，清晰表达该步骤的目的
3. 在使用`execute_step`方法时，需要传入正确的参数类型和数量
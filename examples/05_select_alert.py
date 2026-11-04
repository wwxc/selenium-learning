"""示例 05：下拉框 Select 与 弹窗 Alert。

学习目标
--------
1. **下拉框 Select** —— selenium 专门提供 `Select` 类处理 `<select>` 元素：
   - `select_by_index(i)`          按索引选择（从 0 开始）
   - `select_by_value(v)`          按 option 的 value 属性选择
   - `select_by_visible_text(t)`   按可见文本选择
   - `deselect_*`                  取消选择（仅多选下拉框有效）
   - `first_selected_option`       当前选中的第一个选项
   - `all_selected_options`        所有选中项
   - `options`                     所有选项列表

2. **弹窗 Alert** —— 浏览器原生对话框（非 DOM 元素）：
   - `driver.switch_to.alert` 切换到弹窗对象
   - `alert.text`              读取弹窗文本
   - `alert.accept()`          点"确定"
   - `alert.dismiss()`         点"取消"（confirm 会返回 false）
   - `alert.send_keys(...)`    向 prompt 输入内容

预期现象
--------
在综合控件页操作城市下拉框与兴趣多选列表，控制台打印每次选择结果；
依次触发 alert / confirm / prompt 三种弹窗并处理，页面显示处理结果。

运行
----
    python examples/05_select_alert.py
"""

import sys

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from utils import create_driver, quit_driver, PROJECT_ROOT

PRACTICE = PROJECT_ROOT / "practice"


def demo_select(driver) -> None:
    """演示 Select 下拉框的三种选择方式与状态读取。"""
    driver.get((PRACTICE / "widgets.html").as_uri())

    # ---------- 单选下拉框 ----------
    city = Select(driver.find_element(By.ID, "city"))
    print("[Select] 选项总数：", len(city.options))
    print("[Select] 列表：", [o.text for o in city.options])

    city.select_by_value("sh")
    print("select_by_value('sh')        ->", city.first_selected_option.text)

    city.select_by_visible_text("广州")
    print("select_by_visible_text('广州') ->", city.first_selected_option.text)

    city.select_by_index(4)  # 0:请选择 1:北京 2:上海 3:广州 4:深圳
    print("select_by_index(4)           ->", city.first_selected_option.text)

    # ---------- 多选下拉框 ----------
    hobbies = Select(driver.find_element(By.ID, "hobbies"))
    hobbies.select_by_value("read")
    hobbies.select_by_value("music")
    hobbies.select_by_value("sport")
    print("[多选] 已选中：", [o.text for o in hobbies.all_selected_options])

    # 取消其中一个
    hobbies.deselect_by_value("music")
    print("[多选] 取消音乐后：", [o.text for o in hobbies.all_selected_options])

    # 取消全部（deselect_all 仅对多选下拉框有效）
    hobbies.deselect_all()
    print("[多选] deselect_all 后：", [o.text for o in hobbies.all_selected_options])


def demo_alert(driver) -> None:
    """演示 alert / confirm / prompt 三种弹窗的处理。"""
    # ---------- 1. 普通 alert ----------
    driver.find_element(By.ID, "alert-btn").click()
    alert = driver.switch_to.alert       # 切换到弹窗
    print("[Alert] 文本：", alert.text)
    alert.accept()                       # 点"确定"关闭
    print("[Alert] 已点击确定")

    # ---------- 2. confirm：确定 / 取消 ----------
    driver.find_element(By.ID, "confirm-btn").click()
    alert = driver.switch_to.alert
    print("[Confirm] 文本：", alert.text)
    alert.accept()                       # 确定
    print("[Confirm] 页面反馈：",
          driver.find_element(By.ID, "dialog-result").text)

    driver.find_element(By.ID, "confirm-btn").click()
    driver.switch_to.alert.dismiss()     # 取消
    print("[Confirm] 取消后页面反馈：",
          driver.find_element(By.ID, "dialog-result").text)

    # ---------- 3. prompt：可输入文本 ----------
    driver.find_element(By.ID, "prompt-btn").click()
    alert = driver.switch_to.alert
    print("[Prompt] 文本：", alert.text)
    alert.send_keys("李雷")              # 输入内容（会替换默认值）
    alert.accept()
    print("[Prompt] 页面反馈：",
          driver.find_element(By.ID, "dialog-result").text)


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        demo_select(driver)
        print("-" * 60)
        demo_alert(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

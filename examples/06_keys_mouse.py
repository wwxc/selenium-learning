"""示例 06：键盘 Keys 与鼠标 ActionChains。

学习目标
--------
1. **键盘 Keys** —— 模拟特殊按键与组合键：
   - `Keys.ENTER` / `Keys.TAB` / `Keys.ESCAPE`
   - `Keys.BACKSPACE` / `Keys.DELETE`
   - 组合键：`Keys.CONTROL, "a"`（全选）、`Keys.CONTROL, "c"`（复制）……

2. **鼠标 ActionChains** —— 链式模拟复杂鼠标动作：
   - `move_to_element(el)`      悬停
   - `context_click(el)`        右键
   - `double_click(el)`         双击
   - `drag_and_drop(src, dst)`  拖拽
   - `click_and_hold(el)`       按住不放
   - `.perform()`               最后统一执行

预期现象
--------
在本地综合控件页演示：键盘清空输入、全选输入、回车提交；
鼠标悬停显示菜单、右键、双击、拖拽。

> 注意：ActionChains 的拖拽对 **HTML5 原生 draggable** 元素可能不生效，
> 实际项目里常改用 `execute_script` 模拟 dragstart / drop 事件（见示例 09）。

运行
----
    python examples/06_keys_mouse.py
"""

import sys

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from utils import create_driver, quit_driver, PROJECT_ROOT

PRACTICE = PROJECT_ROOT / "practice"


def demo_keys(driver) -> None:
    """键盘按键：输入、清空、全选、回车提交。"""
    driver.get((PRACTICE / "login.html").as_uri())

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")

    # 输入并清空：BACKSPACE 删除一个字符
    username.send_keys("admin")
    print("[Keys] 输入后：", username.get_attribute("value"))
    username.send_keys(Keys.BACKSPACE)
    print("  按 BACKSPACE 后：", username.get_attribute("value"))
    username.send_keys("n")          # 补回最后一个字符
    print("  再输入 'n' 后：", username.get_attribute("value"))

    # 组合键：CONTROL + A 全选，再输入即整体替换
    username.send_keys(Keys.CONTROL, "a")
    username.send_keys("newuser")
    print("  CONTROL+A 全选后输入 'newuser'：", username.get_attribute("value"))

    # TAB 切换焦点到下一个输入框
    username.send_keys(Keys.TAB)
    print("  按 TAB 后焦点应切到密码框（value 仍为空）：",
          password.get_attribute("value"))

    # 回车提交表单
    password.send_keys("123456")
    password.send_keys(Keys.ENTER)
    print("  按 ENTER 提交后提示：",
          driver.find_element(By.ID, "msg").text)


def demo_mouse(driver) -> None:
    """鼠标动作：悬停、右键、双击、拖拽。"""
    driver.get((PRACTICE / "widgets.html").as_uri())
    actions = ActionChains(driver)

    # ---------- 1. 悬停：显示子菜单，再点击菜单项 ----------
    hover_box = driver.find_element(By.ID, "hover-box")
    actions.move_to_element(hover_box).perform()
    menu_visible = driver.find_element(By.ID, "hover-menu").is_displayed()
    print("[Mouse] 悬停后子菜单可见：", menu_visible)

    # 悬停状态下点击子菜单项（点击会触发 alert）
    driver.find_element(By.ID, "menu-item-1").click()
    alert = driver.switch_to.alert
    print("[Mouse] 点击菜单项触发 alert：", alert.text)
    alert.accept()

    # ---------- 2. 右键（浏览器原生菜单，按 ESC 关闭） ----------
    actions.context_click(driver.find_element(By.ID, "city")).perform()
    print("[Mouse] 已在城市下拉框上右键，按 ESC 关闭浏览器菜单")
    ActionChains(driver).send_keys(Keys.ESCAPE).perform()

    # ---------- 3. 双击 ----------
    actions.double_click(driver.find_element(By.ID, "drag-src")).perform()
    print("[Mouse] 已双击拖拽源元素")

    # ---------- 4. 拖拽 ----------
    src = driver.find_element(By.ID, "drag-src")
    dst = driver.find_element(By.ID, "drop-zone")
    actions.drag_and_drop(src, dst).perform()
    print("[Mouse] drag_and_drop 后放置区文本：", dst.text)

    # ---------- 5. 按住不放 + 移动 + 释放 ----------
    actions.click_and_hold(src).move_to_element(dst).release().perform()
    print("[Mouse] click_and_hold + move + release 执行完成")


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        demo_keys(driver)
        print("-" * 60)
        demo_mouse(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

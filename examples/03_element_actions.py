"""示例 03：元素常用操作。

学习目标
--------
掌握 WebElement 最常用的方法与属性：

- `send_keys()`      输入文本 / 发送按键
- `clear()`          清空输入框内容
- `click()`          点击元素
- `submit()`         提交表单（等价于按回车 / 点提交按钮）
- `text`             获取元素可见文本
- `get_attribute()`  获取指定属性值；`get_property()` 获取 DOM 属性
- `is_displayed()`   是否可见
- `is_enabled()`     是否可用（未被 disabled）
- `is_selected()`    是否被选中（单选 / 复选框）

预期现象
--------
模拟在本地登录页输入账号密码、勾选"记住我"、点击登录，
打印登录反馈文本；随后演示 clear / submit / 状态判断。

运行
----
    python examples/03_element_actions.py
"""

import sys

from selenium.webdriver.common.by import By

from utils import create_driver, quit_driver, PROJECT_ROOT


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        driver.get((PROJECT_ROOT / "practice" / "login.html").as_uri())

        username = driver.find_element(By.ID, "username")
        password = driver.find_element(By.ID, "password")
        login_btn = driver.find_element(By.ID, "login-btn")
        remember = driver.find_element(By.ID, "remember")
        msg = driver.find_element(By.ID, "msg")

        # ---------- 1. send_keys：输入内容 ----------
        username.send_keys("admin")
        password.send_keys("123456")
        print("输入后 value：")
        print("  username =", username.get_attribute("value"))
        print("  password =", password.get_attribute("value"))

        # ---------- 2. 状态判断：is_displayed / is_enabled / is_selected ----------
        print("\n元素状态：")
        print("  username.is_displayed() =", username.is_displayed())
        print("  username.is_enabled()   =", username.is_enabled())
        print("  remember.is_selected()  =", remember.is_selected(), "（勾选前）")
        print("  msg.is_displayed()      =", msg.is_displayed(), "（登录提示，默认隐藏）")

        # ---------- 3. click：勾选"记住我" ----------
        remember.click()
        print("  remember.is_selected()  =", remember.is_selected(), "（勾选后）")

        # ---------- 4. click：点击登录 ----------
        login_btn.click()
        print("\n点击登录后提示：", msg.text)
        print("  msg.is_displayed() =", msg.is_displayed())

        # ---------- 5. clear：清空输入框 ----------
        username.clear()
        print("\nclear() 后 username =", repr(username.get_attribute("value")))

        # ---------- 6. 用 submit 提交表单（不点按钮） ----------
        username.send_keys("admin")
        password.clear()
        password.send_keys("123456")
        password.submit()  # 在表单内的元素上调用 submit，等价于提交所属表单
        print("submit() 后提示：", msg.text)

        # ---------- 7. 获取更多属性 ----------
        print("\n更多属性：")
        print("  login-btn.type        =", login_btn.get_attribute("type"))
        print("  login-btn.tag_name    =", login_btn.tag_name)
        print("  username.get_property('placeholder') =",
              username.get_property("placeholder"))

        # ---------- 8. 获取元素的位置与大小 ----------
        rect = login_btn.rect
        print(f"  login-btn.rect = x={rect['x']}, y={rect['y']}, "
              f"width={rect['width']}, height={rect['height']}")

    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

"""示例 04：等待机制 —— 隐式等待 vs 显式等待。

学习目标
--------
页面有动态加载 / 动画时，元素不会立刻出现。Selenium 提供两种等待：

1. **隐式等待** `driver.implicitly_wait(秒)`
   - 全局生效，设置一次即可；
   - 含义：`find_element` 找不到元素时，最多轮询等待这么久再抛异常。
   - 缺点：只能等"元素出现"，无法等待"元素可见 / 可点击 / 文本变化"。

2. **显式等待** `WebDriverWait(driver, 超时).until(条件)`
   - 针对某一个条件等待，更精确、更灵活，**推荐优先使用**；
   - 常用条件（`expected_conditions`，简写 EC）：
       presence_of_element_located      元素出现在 DOM（不一定可见）
       visibility_of_element_located    元素可见
       element_to_be_clickable          元素可点击
       text_to_be_present_in_element    元素文本包含指定内容
       invisibility_of_element_located  元素不可见 / 消失

预期现象
--------
场景一：点击"加载更多数据"，用显式等待等到文本出现再读取。
场景二：点击"模拟慢加载"，对比"存在"与"可见"两种等待条件。
两个场景都能在超时时间内成功，不会提前报错。

运行
----
    python examples/04_waits.py
"""

import sys

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils import create_driver, quit_driver, PROJECT_ROOT

PRACTICE = PROJECT_ROOT / "practice"


def demo_implicit_wait(driver) -> None:
    """场景 0：隐式等待 —— 全局生效的兜底等待。"""
    driver.get((PRACTICE / "login.html").as_uri())
    # 设置后，之后每次 find_element 最多等 5 秒
    driver.implicitly_wait(5)
    try:
        el = driver.find_element(By.ID, "username")
        print("[隐式等待] 找到元素：", el.tag_name)
    finally:
        # 隐式等待是"会话级"的，演示后可重置为 0，避免影响后续精确等待
        driver.implicitly_wait(0)


def demo_text_wait(driver) -> None:
    """场景一：等待元素文本出现（显式等待 text_to_be_present_in_element）。"""
    driver.get((PRACTICE / "widgets.html").as_uri())
    driver.find_element(By.ID, "lazy-btn").click()

    # 点击后 1.2 秒左右才会出现文本，最多等 5 秒
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "lazy-box"), "数据已加载完成")
    )
    text = driver.find_element(By.ID, "lazy-box").text
    print("[显式等待-文本] 等待成功，读取到：", text)


def demo_visibility_wait(driver) -> None:
    """场景二：对比 presence（存在）与 visibility（可见）两种条件。"""
    driver.get((PRACTICE / "login.html").as_uri())
    driver.find_element(By.ID, "slow-btn").click()

    # presence：元素一直在 DOM 中（只是 display:none），所以会立刻命中
    msg = WebDriverWait(driver, 2).until(
        EC.presence_of_element_located((By.ID, "msg"))
    )
    print("[显式等待-presence] 元素存在，is_displayed =", msg.is_displayed(),
          "（此时可能还隐藏着）")

    # visibility：会一直等到元素真正显示出来（约 1.5 秒后）
    msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "msg"))
    )
    print("[显式等待-visibility] 元素已可见，文本 =", msg.text)


def demo_clickable_wait(driver) -> None:
    """场景三：等待元素可点击（element_to_be_clickable）。"""
    driver.get((PRACTICE / "login.html").as_uri())
    btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "login-btn"))
    )
    print("[显式等待-clickable] 登录按钮可点击，tag =", btn.tag_name)


def main(headless: bool = False) -> None:
    # 这里先不设置隐式等待，场景 0 中再演示
    driver = create_driver(headless=headless)

    try:
        demo_implicit_wait(driver)
        print("-" * 60)
        demo_text_wait(driver)
        print("-" * 60)
        demo_visibility_wait(driver)
        print("-" * 60)
        demo_clickable_wait(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

"""示例 07：多窗口切换 与 iframe 切换。

学习目标
--------
1. **多窗口（多标签页）**
   - `driver.window_handles`        所有窗口句柄列表（按打开顺序）
   - `driver.current_window_handle` 当前窗口句柄
   - `driver.switch_to.window(handle)` 切换到指定窗口
   - `driver.close()`               关闭当前窗口，之后要切回其他窗口

2. **iframe 内嵌页面**
   - `driver.switch_to.frame(定位方式)`  进入 iframe
   - `driver.switch_to.default_content()` 回到最外层页面
   - `driver.switch_to.parent_frame()`    回到上一层（用于嵌套 iframe）
   - Selenium 的 `find_element` **只能在当前 frame 内查找**，切错就找不到元素。

预期现象
--------
点击"新窗口"按钮后有两个窗口句柄；切到新窗口打印标题再关闭；
进入 iframe 点击其中的按钮、读取内部结果，再切回主页面。

运行
----
    python examples/07_window_iframe.py
"""

import sys

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils import create_driver, quit_driver, PROJECT_ROOT

PRACTICE = PROJECT_ROOT / "practice"


def demo_windows(driver) -> None:
    """打开新窗口 → 切换 → 操作 → 关闭 → 切回。"""
    driver.get((PRACTICE / "widgets.html").as_uri())
    original = driver.current_window_handle
    print("[Window] 初始窗口句柄：", original[:8], "...")

    # 点击按钮，触发 window.open(..., '_blank')
    driver.find_element(By.ID, "new-window-btn").click()

    # 等待窗口数量变成 2，再取新的句柄
    WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) == 2)
    handles = driver.window_handles
    new_handle = [h for h in handles if h != original][0]
    print("[Window] 现在共有", len(handles), "个窗口")

    # 切换到新窗口
    driver.switch_to.window(new_handle)
    try:
        # 等新窗口标题加载出来；网络不佳时可能仍为空白，不影响窗口切换演示
        WebDriverWait(driver, 5).until(lambda d: d.title != "")
    except Exception:  # noqa: BLE001
        pass
    print("[Window] 新窗口标题：", driver.title)
    print("[Window] 新窗口地址：", driver.current_url)

    # 关闭新窗口，并切回原窗口
    driver.close()
    driver.switch_to.window(original)
    print("[Window] 关闭新窗口后，切回原窗口标题：", driver.title)


def demo_iframe(driver) -> None:
    """进入 iframe、操作内部元素、切回主文档。"""
    driver.get((PRACTICE / "widgets.html").as_uri())

    # 等待 iframe 出现（srcdoc 内容加载需要一点时间）
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "demo-frame"))
    )

    # 进入 iframe：可用 id / name / WebElement / 索引
    driver.switch_to.frame("demo-frame")

    # 等待 iframe 内部按钮加载出来
    btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "frame-btn"))
    )
    body_text = driver.find_element(By.TAG_NAME, "p").text
    print("[iframe] 内部第一段文字：", body_text)

    btn.click()  # 点击 iframe 内的按钮
    out = driver.find_element(By.ID, "frame-out").text
    print("[iframe] 点击内部按钮后：", out)

    # 切回最外层页面
    driver.switch_to.default_content()

    # 验证已回到主文档：能重新定位外层元素
    outer = driver.find_element(By.TAG_NAME, "h2")
    print("[iframe] 已切回主页面，h2 文本：", outer.text)

    # 提示：嵌套 iframe 时用 switch_to.parent_frame() 逐层返回


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        demo_windows(driver)
        print("-" * 60)
        demo_iframe(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

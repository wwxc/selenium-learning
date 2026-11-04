"""示例 09：执行 JavaScript 与 截图。

学习目标
--------
1. **执行 JavaScript** —— `driver.execute_script(script, *args)`
   - `return ...` 可把 JS 结果返回给 Python（数字、字符串、DOM 元素等）
   - `arguments[0]` 接收传入的 WebElement / 数据
   - 常见用途：滚动页面、修改样式、绕过遮挡点击、读取浏览器信息
   - 返回 DOM 元素时，Selenium 会自动把它封装成 WebElement

2. **截图** —— 保存当前页面 / 指定元素为图片：
   - `driver.save_screenshot(path)`      整页（当前视口）
   - `get_element.screenshot(path)`      只截某个元素
   - `driver.get_screenshot_as_png()`    返回二进制，可直接存文件

预期现象
--------
通过 JS 获取标题、滚动页面、改元素样式、用 JS 点击按钮、用 JS 返回元素；
然后把登录页和登录按钮分别截图保存到 `output/` 目录。

运行
----
    python examples/09_js_screenshot.py
"""

import sys

from selenium.webdriver.common.by import By

from utils.driver_factory import create_driver, quit_driver, PROJECT_ROOT

PRACTICE = PROJECT_ROOT / "practice"
OUTPUT_DIR = PROJECT_ROOT / "output"


def demo_execute_js(driver) -> None:
    """演示 execute_script 的返回、传参、修改页面。"""
    driver.get((PRACTICE / "widgets.html").as_uri())

    # ---------- 1. 返回值：读取页面标题 ----------
    title = driver.execute_script("return document.title")
    print("[JS] document.title ->", title)

    # ---------- 2. 无返回值：滚动页面 ----------
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    pos = driver.execute_script("return window.scrollY")
    print("[JS] 已滚动到页面底部，window.scrollY =", pos)

    driver.execute_script("window.scrollTo(0, 0);")
    print("[JS] 已滚动回顶部，window.scrollY =", driver.execute_script("return window.scrollY"))

    # ---------- 3. 传参：修改元素样式 ----------
    h2 = driver.find_elements(By.TAG_NAME, "h2")

    driver.execute_script(
        """
        let elements = arguments[0];
        for (let i = 0; i < elements.length; i++) {
            elements[i].style.color = 'red';
            elements[i].style.fontSize = '30px';
        }
        """,
        h2
    )
    print("[JS] 已把标题字体改成红色、30px")

    # ---------- 4. 用 JS 点击（可绕过元素被遮挡的情况） ----------
    lazy_btn = driver.find_element(By.ID, "lazy-btn")
    driver.execute_script("arguments[0].click();", lazy_btn)
    print("[JS] 已用 JS 点击“加载更多数据”按钮")

    # ---------- 5. JS 返回 DOM 元素 -> 自动转成 WebElement ----------
    city = driver.execute_script("return document.getElementById('city')")
    print("[JS] JS 返回的元素类型：", type(city).__name__,
          "，tag =", city.tag_name if hasattr(city, "tag_name") else "?")

    # ---------- 6. 读取浏览器信息 ----------
    ua = driver.execute_script("return navigator.userAgent")
    print("[JS] User-Agent ->", ua[:80], "...")


def demo_screenshot(driver) -> None:
    """保存整页截图与元素截图。"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    driver.get((PRACTICE / "login.html").as_uri())

    # 1. 整页（当前视口）截图
    page_path = OUTPUT_DIR / "login_page.png"
    driver.save_screenshot(str(page_path))
    print("[截图] 整页截图已保存：", page_path)
    print("        文件大小：", page_path.stat().st_size, "字节")

    # 2. 只截某个元素
    btn = driver.find_element(By.ID, "login-btn")
    btn_path = OUTPUT_DIR / "login_button.png"
    btn.screenshot(str(btn_path))
    print("[截图] 按钮元素截图已保存：", btn_path)

    # 3. 返回二进制数据（适合上传 / 存数据库等场景）
    png_bytes = driver.get_screenshot_as_png()
    print("[截图] get_screenshot_as_png 返回字节数：", len(png_bytes))


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        demo_execute_js(driver)
        print("-" * 60)
        demo_screenshot(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

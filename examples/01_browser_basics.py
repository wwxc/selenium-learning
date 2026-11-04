"""示例 01：浏览器基础操作。

学习目标
--------
1. 用 driver_factory 启动 / 退出 Edge。
2. 打开网页：`driver.get(url)`。
3. 读取页面信息：`title`、`current_url`、`page_source`。
4. 窗口控制：`get_window_size` / `set_window_size` / `maximize_window`。
5. 浏览器导航：`back()` / `forward()` / `refresh()`。

预期现象
--------
依次打开百度、必应、本地登录页，控制台打印每一步的标题与地址；
最后浏览器自动关闭。带上 `--headless` 参数则不弹出窗口。

运行
----
    python examples/01_browser_basics.py
    python examples/01_browser_basics.py --headless
"""

import sys
import time

from utils import create_driver, quit_driver, PROJECT_ROOT, START_URL


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        # ---------- 1. 打开网页，读取页面信息 ----------
        driver.get(START_URL)
        print("=== 打开百度 ===")
        print("页面标题 :", driver.title)
        print("当前地址 :", driver.current_url)
        print("源码长度 :", len(driver.page_source), "字符")

        # ---------- 2. 窗口大小控制 ----------
        size = driver.get_window_size()
        print(f"\n=== 窗口控制 ===\n当前窗口大小：{size['width']} x {size['height']}")

        driver.set_window_size(1024, 700)
        size = driver.get_window_size()
        print("设置后大小   ：", f"{size['width']} x {size['height']}")
        time.sleep(2)

        driver.maximize_window()
        print("已调用 maximize_window() 最大化窗口")

        # ---------- 3. 打开另一个页面 ----------
        driver.get("https://cn.bing.com")
        print("\n=== 打开必应 ===")
        print("页面标题 :", driver.title)
        print("当前地址 :", driver.current_url)

        # ---------- 4. 浏览器导航：后退 / 前进 / 刷新 ----------
        print("\n=== 导航操作 ===")
        driver.back()
        print("后退后标题 :", driver.title)          # 应回到百度
        driver.forward()
        print("前进后标题 :", driver.title)          # 再次回到必应
        driver.refresh()
        print("刷新后地址 :", driver.current_url)

        # ---------- 5. 打开本地练习页（离线，DOM 稳定） ----------
        local_page = (PROJECT_ROOT / "practice" / "login.html").as_uri()
        driver.get(local_page)
        print("\n=== 打开本地练习页 ===")
        print("页面标题 :", driver.title)
        print("当前地址 :", driver.current_url)

    finally:
        # 无论是否异常，都确保浏览器被关闭，避免残留进程
        quit_driver(driver)
        print("\n浏览器已退出。")


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

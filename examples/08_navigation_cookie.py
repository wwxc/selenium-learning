"""示例 08：导航、Cookie 与 页面源码。

学习目标
--------
1. **浏览器导航**
   - `driver.get(url)`   打开页面
   - `driver.back()`     后退
   - `driver.forward()`  前进
   - `driver.refresh()`  刷新

2. **Cookie 操作**（注意：Cookie 属于具体域名，必须先打开该站点）
   - `driver.get_cookies()`        获取全部 cookie
   - `driver.get_cookie(name)`     获取指定 cookie
   - `driver.add_cookie({...})`    添加 cookie
   - `driver.delete_cookie(name)`  删除指定 cookie
   - `driver.delete_all_cookies()` 清空全部 cookie

3. **页面源码**
   - `driver.page_source`          当前页面 HTML 源码字符串

预期现象
--------
在百度与必应之间前进后退刷新，打印标题变化；
在百度域名下增删 cookie 并打印数量变化；
打印页面源码长度、是否包含关键标签。

运行
----
    python examples/08_navigation_cookie.py
"""

import sys

from utils.driver_factory import create_driver, quit_driver, START_URL


def demo_navigation(driver) -> None:
    """get / back / forward / refresh。"""
    print("=== 导航 ===")
    driver.get(START_URL)
    print("打开百度     -> 标题：", driver.title)

    driver.get("https://cn.bing.com")
    print("打开必应     -> 标题：", driver.title)

    driver.back()
    print("back()       -> 标题：", driver.title)      # 回到百度

    driver.forward()
    print("forward()    -> 标题：", driver.title)      # 再次必应

    driver.refresh()
    print("refresh()    -> 地址：", driver.current_url)


def demo_cookie(driver) -> None:
    """在百度域名下演示 cookie 的增删查。"""
    print("\n=== Cookie ===")
    driver.get(START_URL)  # 确保处于 baidu.com 域名上下文

    # 1. 读取现有 cookie
    cookies = driver.get_cookies()
    print("初始 cookie 数量：", len(cookies))
    for c in cookies[:5]:  # 只打印前 5 个，避免刷屏
        print(f"   {c['name']} = {c['value'][:20]}{'...' if len(c['value']) > 20 else ''}")

    # 2. 添加一个自定义 cookie（domain 需与当前站点匹配）
    driver.add_cookie({
        "name": "study_demo",
        "value": "selenium_learning",
        "domain": ".baidu.com",
    })
    print("添加 study_demo 后：", driver.get_cookie("study_demo"))
    print("现在 cookie 数量：", len(driver.get_cookies()))

    # 3. 删除指定 cookie
    driver.delete_cookie("study_demo")
    print("删除 study_demo 后：", driver.get_cookie("study_demo"))

    # 4. 清空全部 cookie
    driver.delete_all_cookies()
    print("delete_all_cookies 后数量：", len(driver.get_cookies()))


def demo_page_source(driver) -> None:
    """读取页面源码。"""
    print("\n=== 页面源码 ===")
    driver.get(START_URL)

    source = driver.page_source
    print("源码长度：", len(source), "字符")
    print("是否包含 <html> 标签：", "<html" in source.lower())
    print("是否包含 '百度' 关键字：", "百度" in source)

    # 源码中查找某个链接的 href（字符串处理，不依赖页面结构）
    import re
    hrefs = re.findall(r'href="(https?://[^"]+)"', source)
    print("源码中前 3 个 http 链接：")
    for h in hrefs[:3]:
        print("   ", h)


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        demo_navigation(driver)
        demo_cookie(driver)
        demo_page_source(driver)
    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

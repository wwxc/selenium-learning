"""示例 02：八大元素定位方式。

学习目标
--------
Selenium 提供 8 种定位方式（`selenium.webdriver.common.by.By`）：

1.  By.ID                  按 id 属性（最推荐，唯一且稳定）
2.  By.NAME                按 name 属性
3.  By.CLASS_NAME          按 class 属性（多个 class 只能取其中一个）
4.  By.TAG_NAME            按标签名（容易命中多个）
5.  By.LINK_TEXT           按超链接完整文本
6.  By.PARTIAL_LINK_TEXT   按超链接部分文本
7.  By.CSS_SELECTOR        CSS 选择器（推荐，语法简洁）
8.  By.XPATH               XPath 表达式（万能，适合复杂层级）

配套 `find_element`（返还第一个匹配）与 `find_elements`（返还列表）。

预期现象
--------
打开本地登录页，依次用 8 种方式定位并打印元素信息；
最后演示"找不到元素"时会抛出 `NoSuchElementException`。

运行
----
    python examples/02_locators.py
"""

import sys

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from utils import create_driver, quit_driver, PROJECT_ROOT


def describe(element) -> str:
    """把元素的关键属性拼成一行文字，方便打印。"""
    tag = element.tag_name
    text = (element.text or "").strip().replace("\n", " ")
    return f"<{tag}> text={text!r}"


def main(headless: bool = False) -> None:
    driver = create_driver(headless=headless)

    try:
        # 打开本地练习页（离线、DOM 稳定）
        driver.get((PROJECT_ROOT / "practice" / "login.html").as_uri())
        print("已打开本地登录练习页:", driver.title)
        print("-" * 70)

        # ---------- 1. By.ID ----------
        el = driver.find_element(By.ID, "username")
        print("1. By.ID               ->", describe(el))

        # ---------- 2. By.NAME ----------
        el = driver.find_element(By.NAME, "password")
        print("2. By.NAME             ->", describe(el))

        # ---------- 3. By.CLASS_NAME ----------
        el = driver.find_element(By.CLASS_NAME, "card")
        print("3. By.CLASS_NAME       ->", describe(el))

        # ---------- 4. By.TAG_NAME ----------
        el = driver.find_element(By.TAG_NAME, "h2")
        print("4. By.TAG_NAME         ->", describe(el))

        # ---------- 5. By.LINK_TEXT ----------
        el = driver.find_element(By.LINK_TEXT, "前往综合控件页 →")
        print("5. By.LINK_TEXT        ->", describe(el), "href=", el.get_attribute("href"))

        # ---------- 6. By.PARTIAL_LINK_TEXT ----------
        el = driver.find_element(By.PARTIAL_LINK_TEXT, "综合控件")
        print("6. By.PARTIAL_LINK_TEXT->", describe(el))

        # ---------- 7. By.CSS_SELECTOR ----------
        # id 选择器 #xxx、属性选择器 [name='xxx']、类选择器 .xxx
        el = driver.find_element(By.CSS_SELECTOR, "#login-btn")
        print("7. By.CSS_SELECTOR     ->", describe(el), "type=", el.get_attribute("type"))

        # ---------- 8. By.XPATH ----------
        # // 表示任意层级；@ 表示属性；text() 匹配文本
        el = driver.find_element(By.XPATH, "//button[@id='login-btn']")
        print("8. By.XPATH            ->", describe(el))

        print("-" * 70)

        # ---------- find_elements：返回列表 ----------
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"find_elements(TAG_NAME='input') 共找到 {len(inputs)} 个输入框：")
        for i, item in enumerate(inputs, 1):
            print(f"   第 {i} 个：id={item.get_attribute('id')!r} "
                  f"type={item.get_attribute('type')!r}")

        # 找不到时 find_elements 返回空列表（不抛异常）
        empty = driver.find_elements(By.ID, "not-exist-element")
        print(f"find_elements(ID='not-exist-element') -> 返回列表，长度 {len(empty)}")

        # 找不到时 find_element 抛 NoSuchElementException
        try:
            driver.find_element(By.ID, "not-exist-element")
        except NoSuchElementException:
            print("find_element(ID='not-exist-element') -> 抛出 NoSuchElementException（符合预期）")

    finally:
        quit_driver(driver)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)

# Selenium 学习项目

一个循序渐进、可运行、可扩展的 **Selenium Web 自动化测试** 学习项目。
基于工作区已有的 **Python 3.14 + selenium 4.52.0 + msedgedriver** 环境搭建，
示例全部使用 **Edge 浏览器**，代码带中文注释，配套本地练习页面，离线也能跑。

---

## 一、环境说明

| 项目 | 版本 / 内容 |
| --- | --- |
| Python | 3.14.5（工作区 `.venv`） |
| Selenium | 4.52.0（已安装于 `.venv`） |
| 浏览器驱动 | 由 Selenium Manager 自动下载；本地 `msedgedriver.exe` 未纳入仓库 |
| 浏览器 | Microsoft Edge |

### 激活虚拟环境（Windows PowerShell）

```powershell
# 在本项目根目录执行
.\.venv\Scripts\Activate.ps1

# 验证
python -c "import selenium; print(selenium.__version__)"
```

### 安装依赖（若在新机器上）

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

> `msedgedriver.exe` 未纳入 Git 仓库。克隆本项目后本地没有驱动文件，
> `utils/driver_factory.py` 会自动回退到内置的 Selenium Manager，
> 首次运行时联网下载与你 Edge 版本匹配的驱动，无需手工处理。

---

## 二、项目结构

```
selenium学习/
├── README.md                    # 本学习指南
├── requirements.txt             # 依赖清单
├── .gitignore                   # 排除 .venv / 驱动 / IDE 配置等，别上传它们
├── .gitattributes               # 统一换行符（Windows/Linux 协作友好）
├── test.py                      # 原有最小示例（启动边缘→访问百度→退出）
├── msedgedriver.exe             # Edge 驱动（仅本地文件，已被 .gitignore 排除）
│
├── utils/
│   ├── __init__.py
│   └── driver_factory.py        # 浏览器驱动工厂（统一创建 / 配置 Edge）
│
├── practice/                    # 本地练习页面（离线可用，DOM 稳定）
│   ├── login.html               # 登录表单：定位 / 输入 / 点击 / 等待
│   ├── widgets.html             # 综合控件：下拉框 / 单选 / 复选 / 弹窗 / iframe / 新窗口
│   └── frame.html               # widgets.html 内嵌的 iframe 子页面
│
└── examples/                    # 9 个循序渐进的示例脚本
    ├── 01_browser_basics.py     # 浏览器基础操作
    ├── 02_locators.py           # 八大元素定位方式
    ├── 03_element_actions.py    # 元素常用操作
    ├── 04_waits.py              # 显式等待 / 隐式等待
    ├── 05_select_alert.py       # 下拉框 Select 与弹窗 Alert
    ├── 06_keys_mouse.py         # 键盘 Keys 与鼠标 ActionChains
    ├── 07_window_iframe.py      # 多窗口切换与 iframe 切换
    ├── 08_navigation_cookie.py  # 导航 / Cookie / 页面源码
    └── 09_js_screenshot.py      # 执行 JavaScript 与截图
```

---

## 三、快速开始

```powershell
# 1. 激活环境
.\.venv\Scripts\Activate.ps1

# 2. 运行任意示例（在项目根目录执行）
python examples\01_browser_basics.py

# 3. 无头模式运行（不弹窗，适合 CI / 远程）
python examples\02_locators.py --headless
```

> 建议**在项目根目录**运行脚本，`utils` 包才能被正确导入。
> 部分示例会把截图 / 下载文件保存到项目根目录下的 `output/` 目录（自动创建）。

---

## 四、示例与知识点对照

| # | 示例文件 | 核心知识点 |
| --- | --- | --- |
| 01 | `01_browser_basics.py` | 启动 / 退出、`get`、`title`、`current_url`、窗口大小、前进后退刷新、最大化 |
| 02 | `02_locators.py` | `id` `name` `class_name` `tag_name` `link_text` `partial_link_text` `css_selector` `xpath`，`find_element` / `find_elements` |
| 03 | `03_element_actions.py` | `click` `send_keys` `clear` `submit` `text` `get_attribute` `is_displayed` `is_enabled` `is_selected` |
| 04 | `04_waits.py` | `implicitly_wait`、`WebDriverWait` + `expected_conditions`、`presence_of_element_located` |
| 05 | `05_select_alert.py` | `Select` 下拉框（按文本/值/索引选择）、`alert` 弹窗（accept / dismiss / send_keys） |
| 06 | `06_keys_mouse.py` | `Keys` 键盘按键、组合键、`ActionChains` 悬停 / 右键 / 拖拽 / 双击 |
| 07 | `07_window_iframe.py` | `window_handles` 多窗口切换、`switch_to.frame` / `default_content`、nested frame |
| 08 | `08_navigation_cookie.py` | `back` `forward` `refresh`、`get_cookies` / `add_cookie` / `delete_all_cookies`、`page_source` |
| 09 | `09_js_screenshot.py` | `execute_script` 滚动 / 修改样式、`save_screenshot`、元素截图、`get_screenshot_as_file` |

---

## 五、推荐学习路线

1. **先跑通 01**：确认环境、驱动、浏览器能正常启动。
2. **02 + 03 是地基**：元素定位与元素操作是 Selenium 最常用的两招，
   建议打开浏览器开发者工具（F12）配合 `practice/login.html` 反复练习。
3. **04 等待机制**：真实项目中页面动态加载，**显式等待**是必掌握技能。
   先理解"为什么需要等待"，再记住 `WebDriverWait` 的用法。
4. **05 / 06 / 07 处理复杂控件**：下拉框、弹窗、键盘鼠标、iframe、多窗口，
   这些是面试和实战的高频考点。
5. **08 / 09 进阶操作**：导航、Cookie、页面源码、执行 JS、截图，
   为编写完整的自动化用例 / 爬虫打基础。

> 每个示例脚本顶部都有一段说明，写明**学习目标**和**预期现象**，
> 建议先读注释→再看代码→最后自己改一改、跑一跑。

---

## 六、学习建议

- **元素定位优先用 `id`**：唯一且稳定；其次 `css_selector`、`xpath`。
- **不要在 `time.sleep()` 上偷懒**：用显式等待替代固定休眠，速度与稳定性兼得。
- **总是 `driver.quit()`**：示例统一用 `try/finally` 保证浏览器被关闭，避免残留进程。
- **善用开发者工具**：F12 → 元素面板右键 → Copy → Copy selector / Copy XPath，
  能快速得到定位表达式。
- **Page Object 思想**：把"页面元素定位 + 页面操作"封装成类，示例见后续可自行扩展。

---

## 七、常见问题

**Q1：`ModuleNotFoundError: No module named 'utils'`**
> 请在**项目根目录**运行脚本，不要 `cd examples` 后再运行。

**Q2：浏览器闪退 / 驱动版本不匹配**
> 确认 `msedgedriver.exe` 与 Edge 浏览器大版本一致；
> 或删除本地驱动，让 Selenium Manager 自动匹配。

**Q3：无头模式（`--headless`）下某些点击无效？**
> 无头模式窗口较小，建议配合 `--window-size=1920,1080`，示例已默认设置。

**Q4：页面加载超时？**
> `driver_factory.create_driver(page_load_timeout=...)` 可调整；
> 网络不佳时可调大该值，或改用本地 `practice/` 页面练习。

---

## 八、动手练习（建议）

学完示例后，打开 `practice/` 页面，用 Selenium 独立完成下面这些小任务：

1. **登录流程**：打开 `login.html`，输入错误的密码点登录，断言提示"用户名或密码错误"。
2. **下拉框**：在 `widgets.html` 选择"上海"，读取当前选中的文本并打印。
3. **等待**：点击"加载更多数据"后，用 `WebDriverWait` 等到文本出现再打印。
4. **弹窗**：触发 `confirm` 并点击"取消"，读取页面显示的结果。
5. **多窗口**：点击"在新窗口打开页面"，切到新窗口打印标题，再关闭并切回。
6. **iframe**：进入 iframe 点击按钮，读取内部结果，再切回主页面。
7. **表格**：用 XPath 取出"李四"的数学成绩（提示：`//td[text()='李四']/following-sibling::td[2]`）。
8. **截图**：把登录页截图保存到 `output/`，文件名用当前时间戳。

> 小建议：先照抄示例写法跑通，再尝试把 `By.ID` 换成 `By.CSS_SELECTOR` / `By.XPATH`，体会不同定位方式的差别。

---

## 九、后续可扩展方向

- 用 **unittest / pytest** 组织测试用例（示例脚本当前是"演示式"的）。
- 引入 **Page Object Model（POM）** 重构页面操作。
- 用 **Allure / HTMLTestRunner** 生成测试报告。
- 结合 **pytest-html**、**pytest-xdist** 做并行与报告。
- 尝试 **Selenium Grid** 做分布式执行。

祝学习顺利，玩得开心！ 🚀

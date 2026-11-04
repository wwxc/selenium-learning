"""浏览器驱动工厂：统一创建 / 配置 Edge 浏览器实例。

==============================================================================
这个文件是干嘛的？
==============================================================================
在 Selenium 里想操作浏览器，第一步永远是"启动一个浏览器"，也就是拿到一个
`WebDriver` 对象。但直接写启动代码有几行、还容易重复，而且"驱动路径在哪、
要不要无头、窗口多大、超时多少"这些配置散落在每个脚本里不好维护。

因此我们把它封装成一个"工厂函数" create_driver()：示例脚本只需要一行
`driver = create_driver()` 就能拿到一个开好、配好的浏览器，把注意力放在
"学习元素定位 / 操作"上，而不是每次去纠结怎么启动浏览器。

------------------------------------------------------------------------------
先建立三个核心概念（Selenium 4 的启动链路）：
------------------------------------------------------------------------------
1. `Service`  ——  管"驱动"这件事。
   浏览器本身不直接听懂 Python 命令，需要一个"翻译官"：WebDriver 可执行程序
   （这里就是 msedgedriver.exe）。`Service` 只负责告诉 Selenium：
   "驱动文件在哪个路径、用什么参数启动它、日志写到哪"。

2. `Options`  ——  管"浏览器本身的行为"。
   要不要无头（不弹窗口）？窗口多大？关不关掉"自动化提示条"？
   这些都是启动浏览器时传给 Edge/Chromium 的命令行开关，统一塞进 `Options`。

3. `WebDriver` ——  把上面两者"拼起来"并真正启动浏览器。
   `webdriver.Edge(service=..., options=...)` 就是最后这一步。
==============================================================================
"""

from pathlib import Path        # 用 pathlib 优雅地处理文件路径（比字符串拼接安全）
from selenium import webdriver  # 提供 webdriver.Edge 等浏览器入口
from selenium.webdriver.edge.options import Options as EdgeOptions  # Edge 的启动选项
from selenium.webdriver.edge.service import Service as EdgeService  # Edge 驱动的 Service

# =============================================================================
# 下面是几个"模块级常量"，全项目的脚本都可能用到，属于共享配置。
# =============================================================================

# ---------- 项目根目录：utils/ 的上一级 ----------
# __file__             : 本文件所在路径（可能是相对路径）
# .resolve()           : 转成绝对路径，并规范大小写 / 分隔符
# .parents[1]          : Path 的 parents 是一个从"父目录"开始的序列：
#                        parents[0] = utils/ 目录本身
#                        parents[1] = utils/ 的上一级 = 项目根目录
# 得到的 PROJECT_ROOT 就是 "D:\\作业空间\\selenium学习" 这个根目录。
PROJECT_ROOT = Path(__file__).resolve().parents[1]
# ---------- 工作区里已准备好的 Edge 驱动 ----------
# 用 / 运算符拼接路径，等价于 根目录 / "msedgedriver.exe"。
# `Path / "字符串"` 会自动处理分隔符，跨平台通用。
EDGE_DRIVER_PATH = PROJECT_ROOT / "msedgedriver.exe"

# ---------- 默认访问的起始页 ----------
START_URL = "https://www.baidu.com"


def create_driver(
    headless: bool = False,
    window_size: str = "1280,800",
    implicit_wait: float = 0,
    page_load_timeout: float = 30,
) -> webdriver.Edge:
    """创建并返回一个配置好的 Edge WebDriver 实例。

    这是整个项目的"总入口"：调用一次，其余交给它完成。
    它内部依次做了三件事：
       (1) 拼好浏览器启动参数（Options）；
       (2) 定位到驱动可执行文件（Service）；
       (3) 用 `webdriver.Edge(service=, options=)` 真正启动浏览器。

    参数（每个都有默认值，不传就是"最常用"的配置）
    ----
    headless : bool
        是否"无头运行"。无头 = 后台运行、不弹出可视窗口。
        平时调试建议传 False（能亲眼看到浏览器怎么动）；
        放到 CI / 服务器上时传 True，因为没有显示器。

    window_size : str
        浏览器窗口初始大小，格式固定为 "宽,高"（中间用英文逗号）。
        无头模式下窗口默认很小，容易导致某些元素"在视口外"而点不到，
        所以给个合理默认值，减少莫名其妙的失败。

    implicit_wait : float
        "隐式等待"秒数，作用于整个会话、影响后面每一次 find_element。
        含义：找元素时如果暂时找不到，最多再等这么久再抛异常。
        默认 0 = 不启用（示例里通过网络稳定的本地页面，多数场景不需要）。
        ps：这也是一个教学点，详细对比见示例 04。

    page_load_timeout : float
        "页面加载超时"秒数。每次 driver.get() 或导航时，如果整个页面
        超过这个时间还没加载完，就抛 TimeoutException（避免无限卡死）。
        注意它和 implicit_wait 不是一回事：一个管"整页加载"，一个管"找元素"。

    返回
    ----
    selenium.webdriver.Edge
        一个已经启动、并按上述参数配置好的浏览器实例。
    """

    # -------------------------------------------------------------------------
    # 第 1 步：准备浏览器启动参数（Options）
    # -------------------------------------------------------------------------
    options = EdgeOptions()  # 先造一个"空"选项容器，再往里填开关

    # ---- 1.1 是否无头运行 ----
    if headless:
        # `--headless=new` 是 Chromium 系新版推荐的无头写法（Edge 内核就是
        # Chromium）。相比老旧的 `--headless`，"new" 模式的渲染结果更接近
        # 真实浏览器（页面布局、可点击区域更真实）。
        options.add_argument("--headless=new")

    # ---- 1.2 窗口大小 ----
    # 把上面参数里的 window_size 拼成 "--window-size=1280,800" 这样的开关。
    # 写成一行即可：默认走这里；无头时也不会被忽略（上面只是加了 headless，
    # 不会跳过这行）。
    options.add_argument(f"--window-size={window_size}")

    # ---- 1.3 关掉"自动化控制"提示条（可选，纯外观优化） ----
    # Selenium 启动浏览器时，默认会在地址栏下方显示一条
    # "Microsoft Edge 正受到自动测试软件的控制" 的黄色提示。
    # 下面两行是 Chromium 官方给的"去提示"惯用写法：
    #
    # ① `excludeSwitches`：把某些默认开启的开关"从启动参数里排除掉"。
    #    其中 `enable-automation` 就是那条提示条的元凶，排除它即隐藏提示。
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # ② `useAutomationExtension`：不启用 Chromium 的"自动化扩展"。
    #    因为那个扩展主要用于旧版自动化标记，禁用可减少兼容性问题。
    options.add_experimental_option("useAutomationExtension", False)

    # -------------------------------------------------------------------------
    # 第 2 步：定位驱动可执行文件（Service）
    # -------------------------------------------------------------------------
    if EDGE_DRIVER_PATH.exists():
        # 优先用项目里现成的 msedgedriver.exe。
        # 注意：executable_path 参数在旧版 Selenium 是直接传给 webdriver 的，
        # 但 Selenium 4 起改成"先包进 Service 再传"，这也是最推荐的写法。
        # str(EDGE_DRIVER_PATH) 是把 Path 对象转成普通字符串（Service 需要）。
        service = EdgeService(executable_path=str(EDGE_DRIVER_PATH))
    else:
        # 万一驱动文件不见了，就交给"Selenium Manager"兜底：
        # 它是 Selenium 4.6+ 内置的驱动管家，会自动检测本机已安装的 Edge
        # 版本，并联网下载与之匹配的对应版本驱动，无需手工配置。
        # 此时不传 executable_path，让 Service 自己去找。
        service = EdgeService()

    # -------------------------------------------------------------------------
    # 第 3 步：合体 —— 用 Service + Options 真正启动浏览器
    # -------------------------------------------------------------------------
    # service= 告诉它"用哪个驱动执行文件 / 怎么管驱动进程"，
    # options= 告诉它"启动浏览器时带哪些参数"。
    # 返回的 driver 就是后续一切操作的对象。
    driver = webdriver.Edge(service=service, options=options)

    # -------------------------------------------------------------------------
    # 第 4 步：浏览器启动后，再做两个"运行期"配置
    # -------------------------------------------------------------------------
    # ---- 4.1 隐式等待（找元素的默认等待时长） ----
    if implicit_wait:
        # 只有传了 > 0 的值才设置；0 表示不开，调用它也没意义。
        # 一旦设置，之后每次 driver.find_element 找不到元素时，
        # Selenium 会自动重试等待，直到这个时长用完才抛 NoSuchElementException。
        driver.implicitly_wait(implicit_wait)

    # ---- 4.2 页面加载超时（整页加载的上限） ----
    # 和上面的隐式等待是两回事：这是"整个页面加载"的硬上限。
    # 若网络很慢、超过 30 秒都没加载完，就让 get() 抛异常，
    driver.set_page_load_timeout(page_load_timeout)

    # 返回浏览器
    return driver


def quit_driver(driver: webdriver.Edge) -> None:
    """安全关闭浏览器，避免示例脚本因异常退出而残留进程。

    为什么不直接让调用方写 `driver.quit()`？
    --------
    1. 语义清晰：看到 quit_driver 就知道"这是收尾动作"。
    2. 容错：quit() 本身也可能抛异常（例如浏览器已经被手动关掉了、
       或者退出过程中网络请求断开）。这里把它们吞掉，保证：
       - 前面的业务异常不会被"关闭浏览器时的新异常"覆盖；
       - 脚本能优雅结束，不会因为收尾失败而报错吓到学习者。

    说明
    --------
    quit() 与 close() 的区别也是常见考点：
      - close() : 只关闭"当前一个标签页/窗口"（进程可能还在）；
      - quit()  : 关闭整个浏览器、结束所有关联进程，清得最干净。
    自动化里几乎总是用 quit()。
    """
    try:
        driver.quit()
    except Exception:
        # 即使某一步出错，也不要影响主流程的正常结束。
        pass
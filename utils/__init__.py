"""selenium 学习项目 - 公共工具包。

包含浏览器驱动工厂等可复用工具，供 examples 下的示例脚本导入使用。
"""
from .driver_factory import create_driver, quit_driver, PROJECT_ROOT, START_URL

__all__ = [
    "create_driver",
    "quit_driver",
    "PROJECT_ROOT",
    "START_URL"
]
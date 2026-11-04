from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService

# 配置edge浏览器驱动
options = webdriver.EdgeOptions()
service = EdgeService(executable_path='msedgedriver.exe')
driver = webdriver.Edge(service=service, options=options)

# 打开网页
driver.get("https://www.baidu.com")
print(driver.title)

# 关闭浏览器
driver.quit()
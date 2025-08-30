# from selenium import webdriver
# opt=webdriver.ChromeOptions()
# opt.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options=opt)
# driver.get(r"https://github.com/login")

from selenium import webdriver
opt=webdriver.EdgeOptions()
opt.add_experimental_option("detach",True)
driver=webdriver.Edge(options=opt)
driver.get(r"https://github.com/login")
from selenium import webdriver
from time import sleep

opt=webdriver.ChromeOptions()
opt.add_argument("--disable-notifications")

driver=webdriver.Chrome(options=opt)
driver.get(r"https://www.swiggy.com/order-online-near-me")

driver.maximize_window()
sleep(30)

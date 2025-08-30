from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r"https://demowebshop.tricentis.com/")
# driver.get(r"https://shoppersstack.com/")


driver.find_element(By.ID,"small-searchterms").send_keys("xyz@gmail.com")
sleep(5)
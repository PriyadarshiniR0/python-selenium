from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get(r"https://demowebshop.tricentis.com/")
driver.maximize_window()
time.sleep(3)

driver.find_element(By.LINK_TEXT,"Log in").click()
time.sleep(4)

driver.find_element(By.CLASS_NAME,"email").send_keys("xyz@gmail.com")
time.sleep(3)

driver.find_element(By.CLASS_NAME,"password").send_keys("xyz123")
time.sleep(3)

driver.find_element(By.CLASS_NAME,"button-1.login-button").click()
time.sleep(3)
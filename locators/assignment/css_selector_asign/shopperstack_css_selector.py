from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
sleep(3)
drive.get(r"https://shoppersstack.com/user-signin")
drive.maximize_window()

drive.find_element(By.CSS_SELECTOR,"#Email").send_keys("xyz@gmail.com")
sleep(5)

# drive.find_element(By.CSS_SELECTOR,"").send_keys("")
# sleep(5)
#
# drive.find_element(By.CSS_SELECTOR,"").click()
# sleep(5)


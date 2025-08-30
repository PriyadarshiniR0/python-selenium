#from selenium import webdriver
# import time
#
# from selenium.webdriver.common.by import By
#
# drive=webdriver.Chrome()
# time.sleep(5)
# drive.get(r"https://github.com/login")
# drive.maximize_window()
# time.sleep(5)
# drive.find_element(By.ID,"login_field").send_keys("xyz@gmail.com")
# # time.sleep(10)
#
# drive.find_element(By.ID,"password").send_keys("123456")
# time.sleep(10)
# drive.find_element()
#

from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
sleep(5)
drive.get(r"https://www.facebook.com/login")
# drive.maximize_window()
# sleep(3)
drive.find_element(By.ID,"email").send_keys("xyz@gmail.com")
sleep(2)
drive.find_element(By.ID,"pass").send_keys("xyz@123")
sleep(5)
drive.find_element(By.ID,"loginbutton").click()
sleep(20)




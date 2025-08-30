from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
sleep(5)
drive.get(r"https://mail.rediff.com/cgi-bin/login.cgi")
# drive.maximize_window()
# sleep(3)
drive.find_element(By.ID,"login1").send_keys("xyz@gmail.com")
sleep(2)
drive.find_element(By.ID,"password").send_keys("xyz@123")
sleep(5)
drive.find_element(By.CLASS_NAME,"signin-btn").click()
sleep(20)

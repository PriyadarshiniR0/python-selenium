from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Edge()

drive.get(r"https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
drive.maximize_window()
sleep(6)
drive.find_element(By.NAME,"username").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.NAME,"password").send_keys("xyz123")
sleep(6)

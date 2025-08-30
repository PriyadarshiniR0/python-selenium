from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://www.linkedin.com/login")
drive.maximize_window()
sleep(10)
drive.find_element(By.NAME,"session_key").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.NAME,"session_password").send_keys("xyz123")
sleep(5)

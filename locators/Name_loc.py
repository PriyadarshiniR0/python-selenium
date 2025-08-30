# from selenium import webdriver
# from time import sleep
# from selenium.webdriver.common.by import By
# drive=webdriver.Edge()
# sleep(2)
# drive.get(r"https://github.com/login")
# drive.find_element(By.NAME,"login").send_keys("xyz123@gmail.com")
# sleep(3)
# drive.find_element(By.NAME,"password").send_keys("xyz123")
# sleep(3)
# drive.find_element(By.NAME,"commit").click()
# sleep(5)
from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
sleep(3)
drive.get(r"https://www.facebook.com/login")
drive.find_element(By.NAME,"email").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.NAME,"pass").send_keys("xyz123")
sleep(5)
drive.find_element(By.NAME,"login").click()
sleep(10)
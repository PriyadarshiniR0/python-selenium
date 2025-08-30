from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
sleep(3)
drive.get(r"https://login.yahoo.com/")
drive.find_element(By.NAME,"username").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.ID,"createacc").click()
sleep(10)
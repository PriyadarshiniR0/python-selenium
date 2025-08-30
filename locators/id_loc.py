from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Edge()
sleep(5)
drive.get(r"https://demowebshop.tricentis.com/login")
drive.find_element(By.ID,"Email").send_keys("xyz@gmail.com")
sleep(10)
drive.find_element(By.ID,"Password").send_keys("xyz@123")
sleep(10)
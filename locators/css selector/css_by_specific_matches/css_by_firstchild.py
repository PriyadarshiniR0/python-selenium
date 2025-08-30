from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.maximize_window()
drive.get(r"https://www.facebook.com/login")

sleep(2)

drive.find_element(By.CSS_SELECTOR,'#loginform input:first-child#email').send_keys("xyz@gmail.com")
sleep(2)

drive.find_element(By.CSS_SELECTOR,'#loginform input:first-child[name="pass"]').send_keys("xyz012")
sleep(2)

drive.find_element(By.CSS_SELECTOR,'._xkt button:first-child').click()
sleep(5)
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://github.com/login")
drive.maximize_window()
sleep(5)
drive.find_element(By.CSS_SELECTOR,'#login_field').send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.CSS_SELECTOR,"#password").send_keys("sdasffn")
sleep(5)
drive.find_element(By.CSS_SELECTOR,"input[type=submit]").click()
sleep(5)
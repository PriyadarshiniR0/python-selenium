from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

drive=webdriver.Edge()

drive.get(r"https://github.com/login")
drive.maximize_window()
sleep(5)
drive.find_element(By.CLASS_NAME,"form-control.input-block.js-login-field").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.CLASS_NAME,"form-control.form-control.input-block.js-password-field").send_keys("xyz123")
sleep(5)
drive.find_element(By.CLASS_NAME,"btn.btn-primary.btn-block.js-sign-in-button").click()
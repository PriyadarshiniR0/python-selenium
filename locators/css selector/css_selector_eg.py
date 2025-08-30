from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()

drive.get(r"https://github.com/login")
sleep(2)
drive.maximize_window()
drive.find_element(By.CSS_SELECTOR,'input[class="form-control input-block js-login-field"]').send_keys("xyz@gmail.com")
sleep(5)

drive.find_element(By.CSS_SELECTOR,'input[class="form-control form-control input-block js-password-field"]').send_keys("xyz@123")
sleep(5)
drive.find_element(By.CSS_SELECTOR,'input[type="submit"]').click()
from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.maximize_window()
drive.get(r"https://github.com/login")

drive.find_element(By.CSS_SELECTOR,'div.auth-form-body.mt-3>form>input#login_field').send_keys("xyz@gmail.com")
sleep(2)

drive.find_element(By.CSS_SELECTOR,"div.auth-form-body.mt-3>form>div>label+input").send_keys("xyz0123")
sleep(2)

drive.find_element(By.CSS_SELECTOR,'').click()
sleep(5)
from selenium import  webdriver
from time import sleep
from selenium.webdriver.common.by import By


drive=webdriver.Chrome()
drive.get(r"https://github.com/login")
drive.find_element(By.CSS_SELECTOR,'form[data-turbo="false"]>input[name="login"]').send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.CSS_SELECTOR,'.position-relative>#password').send_keys("xyz123")
sleep(5)
drive.find_element(By.CSS_SELECTOR,'.position-relative>input[type="submit"]').click()
sleep(5)


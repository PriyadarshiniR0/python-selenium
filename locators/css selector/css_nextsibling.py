from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://www.facebook.com/login")
drive.maximize_window()

sleep(2)

drive.find_element(By.CSS_SELECTOR,"div#loginform>input+div>input").send_keys("xyz@gmail.com")
sleep(2)

drive.find_element(By.CSS_SELECTOR,'div#loginform>input+div+div>div>div>input').send_keys('xyz@123')
sleep(2)

drive.find_element(By.CSS_SELECTOR,'div#loginform>input+div+div+div>button').click()
sleep(5)
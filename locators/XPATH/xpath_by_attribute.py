from time import sleep

from selenium.webdriver.common.by import By

from selenium import webdriver

drive=webdriver.Chrome()
drive.get(r"https://www.facebook.com/login")

drive.maximize_window()
sleep(2)

drive.find_element(By.XPATH,'//input[@id="email"]').send_keys('xyz@gmail.com')
sleep(2)

drive.find_element(By.XPATH,'//input[@name="pass"]').send_keys('123446')
sleep(2)

drive.find_element(By.XPATH,'//button[@id="loginbutton"]').click()
sleep(5)
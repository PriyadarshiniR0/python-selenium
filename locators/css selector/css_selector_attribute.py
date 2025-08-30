from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Edge()

drive.get(r"https://www.facebook.com/login")
sleep(2)
drive.maximize_window()
drive.find_element(By.CSS_SELECTOR,"input[aria-label='Email address or phone number']").send_keys("xyz@gmail.com")
sleep(5)

drive.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys("123456")
sleep(5)
from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()

drive.get(r"https://www.facebook.com/login")
drive.maximize_window()

sleep(5)
drive.find_element(By.CSS_SELECTOR,"input[placeholder^='Email address ']").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.CSS_SELECTOR,"input[autocomplete^='current']").send_keys("123456")
sleep(5)
drive.find_element(By.CSS_SELECTOR,'button[id^="loginb"]').click()








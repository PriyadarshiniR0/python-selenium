from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"https://www.facebook.com/login")
sleep(5)
drive.find_element(By.CSS_SELECTOR,"div#email_container>#email").send_keys("xyz@gmail.com")

sleep(5)
drive.find_element(By.CSS_SELECTOR,"div._55r1._1kbt>#pass").send_keys("xyz123")
sleep(5)
drive.find_element(By.CSS_SELECTOR,"div._xkt>#loginbutton").click()
sleep(5)
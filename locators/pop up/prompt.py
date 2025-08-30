from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"file:///D:/bootstrap/prompt.html")

drive.maximize_window()
sleep(2)

drive.find_element(By.NAME,"prompt_alert").click()
sleep(2)

drive.switch_to.alert.send_keys("Riya")
sleep(2)

drive.switch_to.alert.accept()
sleep(2)

drive.find_element(By.NAME,"prompt_alert").click()
sleep(2)

drive.switch_to.alert.dismiss()
sleep(2)
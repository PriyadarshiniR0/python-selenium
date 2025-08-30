from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"file:///D:/bootstrap/simple.html")

drive.maximize_window()
sleep(2)

drive.find_element(By.NAME,"simple").click()
sleep(2)

drive.switch_to.alert.accept()
sleep(2)
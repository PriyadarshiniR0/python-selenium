from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By


drive=webdriver.Chrome()
drive.get(r"https://github.com/login")

drive.maximize_window()
sleep(5)

drive.find_elements(By.TAG_NAME,"a")




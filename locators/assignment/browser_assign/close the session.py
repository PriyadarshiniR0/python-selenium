from time import sleep

from selenium import webdriver


drive =webdriver.Chrome()
drive.maximize_window()
sleep(3)

drive.get(r"https://www.instagram.com/accounts/login/")

drive.close()
sleep(3)
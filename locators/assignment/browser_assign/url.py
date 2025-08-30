from time import sleep

from selenium import webdriver


drive =webdriver.Chrome()
drive.maximize_window()
sleep(3)

drive.get(r"https://www.instagram.com/accounts/login/")

print(drive.current_url)
sleep(3)
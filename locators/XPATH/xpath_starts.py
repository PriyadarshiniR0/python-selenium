from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://github.com/login")
sleep(5)

drive.find_element(By.XPATH,"")

#//html[body[div[div[main[div[div[form[input[@id="login_field"]]]]]]]]] traverse
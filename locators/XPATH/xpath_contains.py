from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Edge()
drive.get(r"https://the-internet.herokuapp.com/login")

drive.maximize_window()
sleep(2)

drive.find_element(By.XPATH,'//input[contains(@name ,"username")]').send_keys("Kim Taekook")
sleep(2)

drive.find_element(By.XPATH,"//input[contains(@id,'password')]").send_keys("123456")
sleep(2)

drive.find_element(By.XPATH,'//i[contains(text(),"Login")]').click()
sleep(2)
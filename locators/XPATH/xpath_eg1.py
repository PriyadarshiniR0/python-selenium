from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()
drive.get(r"https://github.com/login")
drive.maximize_window()
sleep(5)
drive.find_element(By.XPATH,'html/body/div/div[3]/main/div/div[4]/form/input[3]').send_keys('xyz@gmail.com')
sleep(5)
drive.find_element(By.XPATH,'html/body/div/div[3]/main/div/div[4]/form/div/input').send_keys('123456')
sleep(5)
drive.find_element(By.XPATH,'html/body/div/div[3]/main/div/div[4]/form/div/input[13]').click()

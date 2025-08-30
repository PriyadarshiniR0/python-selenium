from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"https://www.facebook.com/login")

drive.maximize_window()
sleep(5)

drive.find_element(By.XPATH,"/html/body/div/div/div/div/div[2]/div[2]/form/div/div/input").send_keys("xyz@gmail.com")
sleep(5)

drive.find_element(By.XPATH,'/html/body/div/div/div/div/div[2]/div[2]/form/div/div[2]/div/div/input').send_keys("123456")
sleep(5)

drive.find_element(By.XPATH,'/html/body/div/div/div/div/div[2]/div[2]/form/div/div[3]/button').click()
sleep(5)
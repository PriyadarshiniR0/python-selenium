from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()

drive.get(r"https://demowebshop.tricentis.com/")
sleep(2)

drive.find_element(By.XPATH,'(//a[normalize-space(text())="Books"])[1]').click()
sleep(2)

drive.find_element(By.XPATH,'(//a[normalize-space(text())="Computers"])[1]').click()
sleep(2)

drive.find_element(By.XPATH,'(//a[normalize-space(text())="Electronics"])[1]').click()
sleep(5)
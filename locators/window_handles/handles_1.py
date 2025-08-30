from selenium import webdriver
from selenium.webdriver.common.by import By

from time import sleep

drive=webdriver.Chrome()

drive.get(r"https://www.facebook.com/login/")

sleep(2)

drive.find_element(By.LINK_TEXT,'Meta Store').click()

handle=drive.window_handles

drive.switch_to.window(handle[1])

drive.find_element(By.XPATH,'(//span[text()="Learn more"])[1]')
sleep(2)

drive.switch_to.window(handle[0])

drive.find_element(By.LINK_TEXT,'Sign up for Facebook').click()

sleep(2)
from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By
drive= webdriver.Chrome()
sleep(5)
drive.get(r"https://in.indeed.com/")
drive.maximize_window()
sleep(5)

drive.find_element(By.CSS_SELECTOR,"#text-input-what").send_keys("Python developer")
sleep(5)

drive.find_element(By.CSS_SELECTOR,"#text-input-where").send_keys("Bangalore,Karnataka,India")
sleep(5)

drive.find_element(By.CSS_SELECTOR,"button[type=submit]").click()
sleep(5)


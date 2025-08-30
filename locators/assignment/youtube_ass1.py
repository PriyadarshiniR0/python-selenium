from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"https://www.youtube.com/")
drive.maximize_window()
sleep(5)
drive.find_element(By.NAME,"search_query").send_keys("Python based interview questions")

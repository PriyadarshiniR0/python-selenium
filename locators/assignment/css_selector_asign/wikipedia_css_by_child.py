from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()

drive.get(r"https://www.wikipedia.org/")
drive.maximize_window()
sleep(5)
drive.find_element(By.CSS_SELECTOR,'div.search-input>#searchInput').send_keys("Python selenium syllabus for interview")
sleep(5)
drive.find_element(By.CSS_SELECTOR,'fieldset>button[type="submit"]').click()
sleep(5)
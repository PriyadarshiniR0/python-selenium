from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get(r"https://www.file.io/")

driver.maximize_window()
sleep(2)

file=r"C:/Users/priya/Downloads/flask.pdf"

upload=driver.find_element(By.ID,"select-files-input")
upload.send_keys(file)
sleep(10)

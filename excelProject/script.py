import openpyxl
from selenium import webdriver
import time

from selenium.webdriver.common.by import By

file_path = r"config.xlsx"
wb = openpyxl.load_workbook(file_path)
sheet = wb.active
url = sheet.cell(row=2,column=1).value
print(url)
username = sheet.cell(row=2,column=2).value
print(username)
password = sheet.cell(row=2,column=3).value
print(password)

driver = webdriver.Chrome()
driver.get(url)
driver.maximize_window()
time.sleep(20)
driver.find_element(By.NAME,"username").send_keys(username)
time.sleep(2)
driver.find_element(By.NAME,"password").send_keys(password)
time.sleep(2)
driver.find_element(By.XPATH,'//button[normalize-space((text)="Login")]').click()
time.sleep(4)
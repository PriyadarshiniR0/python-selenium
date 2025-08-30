import csv

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

filepath=r"C:\Users\priya\PycharmProjects\CSVProject\config.csv"
with open(filepath,"r") as f:
    reader=csv.DictReader(f)
    print(reader)
    data=next(reader)
    print(data)

url = data['url']
username = data['username']
password = data['password']

driver=webdriver.Chrome()

driver.get(url)
sleep(5)

driver.find_element(By.NAME,'username').send_keys(username)
sleep(2)

driver.find_element(By.NAME,'password').send_keys(password)
sleep(2)

driver.find_element(By.XPATH,'//button[normalize-space((text)="Login")]').click()
sleep(2)
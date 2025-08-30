from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import json

file_path=r"C:\Users\priya\PycharmProjects\JsonProject\config.json"
with open(file_path,"r")as f:
    data=json.load(f)
    # print(data)

url=data["url"]
email=data["email"]
password=data["password"]

driver=webdriver.Chrome()
driver.get(url)

driver.find_element(By.ID,"email").send_keys(email)
sleep(2)

driver.find_element(By.ID,"pass").send_keys(password)
sleep(2)

driver.find_element(By.ID,"loginbutton").click()
sleep(2)


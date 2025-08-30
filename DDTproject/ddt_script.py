from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

from read_properties import read_properties

props=read_properties(r"C:\Users\priya\PycharmProjects\DDTproject\config.properties")
print(props)

url=props.get('url')
username=props.get('username')
password=props.get('password')

driver=webdriver.Chrome()
driver.get(url)
driver.maximize_window()

driver.find_element(By.NAME,'username').send_keys(username)

sleep(2)

driver.find_element(By.NAME,'password').send_keys(password)
sleep(2)

driver.find_element(By.XPATH,'//button[normalize-space((text)="Login")]').click()
sleep(2)

driver.quit()
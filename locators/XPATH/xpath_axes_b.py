from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver=webdriver.Chrome()
driver.get(r"https://github.com/login")

driver.find_element(By.XPATH,'//div[@id="js-flash-container"]//following::input[@id="login_field"]').send_keys("xyz@gmail.com")
sleep(52)

driver.find_element(By.XPATH,'//div[@id="js-flash-container"]//following::input[@id="password"]').send_keys('123456')
sleep(2)

driver.find_element(By.XPATH,'//div[@id="js-flash-container"]//following::input[@name="commit"]').click()
sleep(5)














































































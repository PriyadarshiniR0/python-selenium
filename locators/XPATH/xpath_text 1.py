from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r'https://www.instagram.com/accounts/login/')

driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH,'//span[text()="Sign up"]').click()
sleep(2)
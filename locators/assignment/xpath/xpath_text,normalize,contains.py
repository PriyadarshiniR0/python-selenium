from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r'https://github.com/login')

driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH,'').send_keys('kimjtaehyung@gmail.com')
sleep(2)

driver.find_element(By.XPATH,'').send_keys('3012199')
sleep(2)

driver.find_element(By.XPATH,'').click()
sleep(2)
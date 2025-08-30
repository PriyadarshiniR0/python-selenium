from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r'https://the-internet.herokuapp.com/login')

driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH,'//input[normalize-space(@name)="username"]').send_keys('Kim taehyung')
sleep(2)

driver.find_element(By.XPATH,'//input[normalize-space(@id)="password"]').send_keys('3012199')
sleep(2)

driver.find_element(By.XPATH,'//i[normalize-space(text())="Login"]').click()
sleep(2)
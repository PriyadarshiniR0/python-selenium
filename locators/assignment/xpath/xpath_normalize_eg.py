from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r'https://www.instagram.com/accounts/login/')

driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH,"//input[contains(@name,'username')]").send_keys('kimjtaehyung30')
sleep(2)

driver.find_element(By.XPATH,"//input[contains(@name,'password')]").send_keys('3012199')
sleep(2)

# driver.find_element(By.XPATH,"//button[contains(@type,'submit')]").click()
driver.find_element(By.XPATH,"//div[contains(text(),'Log in')]").click()
sleep(2)
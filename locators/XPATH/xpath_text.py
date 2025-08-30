from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r'https://www.facebook.com/login')

driver.maximize_window()
sleep(2)

driver.find_element(By.XPATH,'//a[text()="Forgotten account?"]').click()
sleep(2)
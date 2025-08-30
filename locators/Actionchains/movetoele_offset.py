
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver=webdriver.Chrome()

action=ActionChains(driver)
driver.get(r'https://www.flipkart.com/')
driver.maximize_window()

electronics=driver.find_element(By.XPATH,"//span[text()='Electronics']")
action.move_to_element(electronics)
action.pause(2).perform()

action.move_to_element_with_offset(electronics,100,0)
action.pause(2).perform()
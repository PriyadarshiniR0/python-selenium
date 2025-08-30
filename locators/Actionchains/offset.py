
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver=webdriver.Chrome()

action=ActionChains(driver)
driver.get(r'https://www.flipkart.com/')
driver.maximize_window()

fashion=driver.find_element(By.XPATH,'//span[text()="Fashion"]')
action.move_to_element(fashion)
action.pause(2).perform()

action.move_by_offset(100,0)
action.pause(2).perform()
# action.move_by_offset(200,0)
# action.pause(2).perform()

# action.move_by_offset(300,0)
# action.pause(2).perform()

# search=driver.find_element(By.XPATH,'//input[@name="q"]')
# action.move_to_element(search)
# action.pause(2).perform()
#
# action.move_by_offset(100,0)
# action.pause(2).click()
# action.pause(2).perform()




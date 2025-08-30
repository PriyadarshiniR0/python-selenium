from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
action=ActionChains(driver)
driver.get(r"https://www.flipkart.com/")
driver.maximize_window()
action.pause(2).perform()

search=driver.find_element(By.NAME,'q')
action.click(search)
action.pause(2).perform()
action.context_click(search)
action.pause(2).perform()
search.send_keys("computers")
action.double_click(search)
action.pause(2).perform()
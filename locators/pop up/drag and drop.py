from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
action=ActionChains(driver)
driver.get(r"https://demo.automationtesting.in/Static.html")
driver.maximize_window()
action.pause(2).perform()

drag=driver.find_element(By.ID,'angular')
drop=driver.find_element(By.ID,'droparea')
action.drag_and_drop(drag,drop).perform()
action.pause(2).perform()


drag=driver.find_element(By.ID,'mongo')
drop=driver.find_element(By.ID,'droparea')
action.drag_and_drop(drag,drop).perform()
action.pause(2).perform()

drag=driver.find_element(By.ID,'node')
drop=driver.find_element(By.ID,'droparea')
action.drag_and_drop(drag,drop).perform()
action.pause(2).perform()
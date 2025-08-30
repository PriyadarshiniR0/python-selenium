from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver=webdriver.Chrome()
driver.maximize_window()


driver.get(r"https://www.flipkart.com/")
action=ActionChains(driver)

action.pause(2).perform()

link=driver.find_element(By.XPATH,"//span[text()='Mobiles & Tablets']")
action.click_and_hold(link).perform()
action.pause(5).perform()

action.release(link).perform()
action.pause(2).perform()

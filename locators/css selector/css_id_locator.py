from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get(r"https://www.facebook.com/login")
driver.maximize_window()
sleep(5)
driver.find_element(By.CSS_SELECTOR,"#email").send_keys("xyz@gmail.com")
sleep(5)
driver.find_element(By.CSS_SELECTOR,"input#pass").send_keys("xyz123")
sleep(5)
# driver.find_element(By.CSS_SELECTOR,'button#loginbutton').click()
driver.find_element(By.CSS_SELECTOR,"#loginbutton").click()
sleep(5)
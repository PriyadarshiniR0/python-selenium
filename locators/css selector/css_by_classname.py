from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
driver=webdriver.Edge()
sleep(5)
driver.get(r"https://www.facebook.com/login")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR,"input.inputtext._55r1.inputtext._1kbt.inputtext._1kbt").send_keys("xyz@gmail.com")
sleep(5)
driver.find_element(By.CSS_SELECTOR,".inputtext._55r1.inputtext._9npi.inputtext._9npi").send_keys("xyz123")
sleep(5)
driver.find_element(By.CSS_SELECTOR,"._42ft._4jy0._52e0._4jy6._4jy1.selected._51sy").click()
sleep(5)


from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
import time
driver.get(r"https://demoqa.com/text-box")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'input[placeholder^="Full"]').send_keys("Kim Taehyung")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'input[placeholder$="com"').send_keys("RJJSVJ@gmail.com")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'textarea[placeholder*=" Address"]').send_keys("Marathahalli,Karanataka,India")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'textarea[id^="permanent"]').send_keys("Vellore,TamilNadu,India")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'button[class*="btn-primary"]').click()
time.sleep(5)
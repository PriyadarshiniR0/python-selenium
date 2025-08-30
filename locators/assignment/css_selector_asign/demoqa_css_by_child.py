# from selenium import webdriver
# from time import sleep
# from selenium.webdriver.common.by import By
# drive=webdriver.Chrome()
#
# drive.get(r"https://demoqa.com/text-box")
# drive.maximize_window()
# sleep(5)
# drive.find_element(By.CSS_SELECTOR,'div.col-md-9.col-sm-12>#userName').send_keys("")
# sleep(5)
# drive.find_element(By.CSS_SELECTOR,'').send_keys("")
# sleep(5)

from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
import time
driver.get(r"https://demoqa.com/text-box")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'div.col-md-9.col-sm-12>input#userName').send_keys("Kim Taehyung")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'div.col-md-9.col-sm-12>input#userEmail').send_keys("adbcdswer1@gmail.com")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'div.col-md-9.col-sm-12>textarea#currentAddress').send_keys("Marathahalli")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'div.col-md-9.col-sm-12>textarea#permanentAddress').send_keys("Marathalli")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,'div.text-right.col-md-2.col-sm-12>button#submit').click()
time.sleep(3)
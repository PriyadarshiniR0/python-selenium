from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

drive =webdriver.Chrome()
sleep(3)
drive.get(r"https://www.facebook.com/login")
drive.maximize_window()

drive.find_element(By.CLASS_NAME,"inputtext._55r1.inputtext._1kbt.inputtext._1kbt").send_keys("xyz@gmail.com")
sleep(5)
drive.find_element(By.CLASS_NAME,"inputtext._55r1.inputtext._9npi.inputtext._9npi").send_keys("123456")
sleep(5)
drive.find_element(By.CLASS_NAME,"_42ft._4jy0._52e0._4jy6._4jy1.selected._51sy").click()
sleep(8)

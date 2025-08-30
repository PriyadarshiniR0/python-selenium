from selenium import webdriver
import time
drive=webdriver.Chrome()

drive.get(r"https://www.facebook.com/login")
time.sleep(2)

drive.execute_script("window.scrollBy(0,500)")
time.sleep(2)

drive.execute_script("window.scrollBy(0,-500)")
time.sleep(2)


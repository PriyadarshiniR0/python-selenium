from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

drive=webdriver.Chrome()
drive.get(r"https://netbanking.hdfcbank.com/netbanking/")
drive.maximize_window()

# drive.switch_to.frame("login_page")
# sleep(2)


drive.find_element(By.NAME,"fldLoginUserId").send_keys("Riya")
sleep(2)


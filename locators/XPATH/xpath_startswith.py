from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
sleep(2)

drive.find_element(By.XPATH,"//input[starts-with(@name,'username')]").send_keys("Admin")
sleep(2)

drive.find_element(By.XPATH,"//input[starts-with(@name,'password')]").send_keys("admin123")
sleep(2)

#drive.find_element(By.XPATH,"//button[starts-with(@type,'submit')]").click()
drive.find_element(By.XPATH,'//button[normalize-space(text()="Login")]').click()
sleep(5)
# from selenium import webdriver
#
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
# drive=webdriver.Chrome()
#
# drive.get(r"https://github.com/login")
#
# drive.maximize_window()
# sleep(5)
#
# drive.find_element(By.XPATH,'//input[@name="login"]').send_keys('xyz@gmail.com')
# sleep(2)
#
# drive.find_element(By.XPATH,'//input[@name="password"]').send_keys('123456')
# sleep(2)
#
# drive.find_element(By.XPATH,'//input[@name="commit"]').click()
# sleep(5)


from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import By

drive=webdriver.Chrome()

drive.get(r"https://www.instagram.com/accounts/login/")

drive.maximize_window()
sleep(5)

drive.find_element(By.XPATH,'//input[@name="username"]').send_keys('xyz@gmail.com')
sleep(2)

drive.find_element(By.XPATH,'').send_keys('123456')
sleep(2)

drive.find_element(By.XPATH,'').click()
sleep(5)
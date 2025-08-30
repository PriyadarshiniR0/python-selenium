from time import sleep

from selenium.webdriver.common.by import By

from selenium import webdriver

drive=webdriver.Chrome()
drive.get(r"https://www.facebook.com/login")

drive.maximize_window()
sleep(2)

# drive.find_element(By.XPATH,'//div[@id="loginform"]//preceding::input[@id="email"]').send_keys('xyz@gmail.com')
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//preceding::input[@id="pass"]').send_keys('123446')
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//preceding::button[@id="loginbutton"]').click()
# sleep(5)

# drive.find_element(By.XPATH,'//div[@id="loginform"]//following::input[@id="email"]')
# sleep(5)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//following::input[@id="pass"]')
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//following::button[@id="loginbutton"]').click()
# sleep(5)

# drive.find_element(By.XPATH,'//div[@id="loginform"]//parent::div/input[@id="email"]').send_keys("xyz@gmail.com")
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//parent::div/input[@id="pass"]').send_keys("123456")
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//parent::div/button').click()
# sleep(5)

# drive.find_element(By.XPATH,'//div[@id="loginform"]//ancestor::div/input[@id="email"]').send_keys("xyz@gmail.com")
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//ancestor::div/input[@id="pass"]').send_keys('123456')
# sleep(2)
#
# drive.find_element(By.XPATH,'//div[@id="loginform"]//ancestor::div/button').click()
# sleep(5)


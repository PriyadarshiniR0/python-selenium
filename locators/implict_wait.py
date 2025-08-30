# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver=webdriver.Chrome()
#
# driver.get(r"https://demowebshop.tricentis.com/")
# driver.maximize_window()
#
# driver.implicitly_wait(15)
# driver.find_element(By.ID,"small-searchterms").click()
#
# driver.find_element(By.NAME,"username").send_keys("xyz@gmail.com")

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get(r"https://www.instagram.com/accounts/login/")
driver.maximize_window()

driver.implicitly_wait(15)
driver.find_element(By.NAME,"username")

driver.find_element(By.ID,"small-searchterms").click()


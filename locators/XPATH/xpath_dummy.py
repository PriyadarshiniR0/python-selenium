from selenium import webdriver

from time import sleep

from selenium.webdriver.common.by import (By)

drive=webdriver.Chrome()

drive.get("file:///C:/Users/priya/Downloads/Trailing.html")
drive.maximize_window()
sleep(2)


# drive.find_element(By.XPATH,"//button[normalize-space(text())='Click Here']").click()
#sleep(2)

drive.find_element(By.XPATH,"//button[contains(text(),'Click Here')]").click()
sleep(2)

drive.find_element(By.XPATH,"//button[normalize-space(text())='Buy Now']").click()
#sleep(2)


sleep(5)


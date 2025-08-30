from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

drive=webdriver.Chrome()
drive.get(r"https://www.dream11.com/fantasy-cricket")
drive.maximize_window()

# drive.switch_to.frame("send-sms-iframe")
# sleep(2)
#
# drive.find_element(By.ID,'regEmail').send_keys("9876543210")
# sleep(2)
#
# drive.find_element(By.NAME,"loginsubmit").click()
# sleep(2)

drive.switch_to.frame(0)
sleep(2)

drive.find_element(By.ID,'regEmail').send_keys("9876543210")
sleep(2)

drive.switch_to.parent_frame()
drive.find_element(By.LINK_TEXT,"Cricket Fantasy Leagues").click()

drive.back()
sleep(2)

drive.switch_to.frame(0)
sleep(2)

drive.find_element(By.NAME,"loginsubmit").click()
sleep(2)


drive.switch_to.default_content()
drive.find_element(By.LINK_TEXT,"Fantasy Point System").click()
sleep(5)


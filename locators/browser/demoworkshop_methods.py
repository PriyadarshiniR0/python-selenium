from selenium import webdriver

from selenium.webdriver.common.by import By

from time import sleep

drive=webdriver.Chrome()
# drive.get(r"https://demowebshop.tricentis.com/")

drive.maximize_window()
sleep(2)

# search=drive.find_element(By.ID,"small-searchterms")
#
# print(search.is_displayed())
#
# print(search.is_selected())
#
# print(search.is_enabled())

# search.send_keys("Electronics")

# search.send_keys("Jewelery")
# sleep(5)
#
# search.clear()
# sleep(2)

# radio=drive.find_element(By.XPATH,'//input[@id="pollanswers-1"]')
#
 # radio.click()
#
# print(radio.is_displayed())
#
# print(radio.is_enabled())
#
# print(radio.is_selected())

drive.get(r"https://demowebshop.tricentis.com/register")
sleep(2)

# g=drive.find_element(By.CSS_SELECTOR,'#gender-female')
#
# # g.click()
#
# print(g.is_displayed())
#
# print(g.is_enabled())
#
# print(g.is_selected())

r=drive.find_element(By.ID,"register-button")

r.click()

print(r.is_displayed())

print(r.is_enabled())

print(r.is_selected())

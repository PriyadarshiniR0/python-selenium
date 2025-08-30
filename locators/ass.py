from selenium import webdriver
from time import sleep

from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ...............................1st question answer.................................................................................


# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get(r'https://www.facebook.com/login/')

# email=driver.find_element(By.ID,'email')
# email.send_keys('xyz@gmail.com')
# wait=WebDriverWait(driver,30)
# wait.until(EC.element_to_be_clickable(driver.find_element(By.ID,'loginbutton')))

# psd=driver.find_element(By.ID,'pass')
# psd.send_keys(Keys.TAB)
# time.sleep(2)

# ....................................2nd question answer..........................................................................



# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get(r'https://www.facebook.com/login/')

# email=driver.find_element(By.ID,'email')
# # wait=WebDriverWait(driver,30)
# # wait.until(EC.visibility_of(email))

# email.send_keys('xyz@gmail.com')
# email.send_keys(Keys.BACKSPACE)
# email.send_keys(Keys.CONTROL+'a')
# email.send_keys(Keys.BACKSPACE)
#sleep(4)

# .....................................3rd question answer..................................................................................


# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get(r'https://www.facebook.com/login/')
# email=driver.find_element(By.ID,'email')
# email.send_keys('xyz@gmail.com')
# email.send_keys(Keys.HOME)
# sleep(2)


# .....................................4th question answer..................................................................................

# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get(r'https://www.facebook.com/login/')  # Launch application
#
#
# # Simulate Ctrl + t for new tab (browser behavior may vary)
# body = driver.find_element(By.ID,'email')
# body.send_keys(Keys.CONTROL + "t")
#
# # Selenium can't control the new tab directly unless you use:
# driver.switch_to.new_window('tab')
# driver.get("https://www.facebook.com/")

# # .....................................5th question answer..................................................................................
# driver=webdriver.Chrome()
# driver.maximize_window()
# # driver.get(r'https://www.facebook.com/login/')
# driver.get(r"https://github.com/login")
# input_field = driver.find_element(By.ID,'login_field')
# input_field.send_keys(Keys.SHIFT + "hello world")
# sleep(5)

#  .....................................6th question answer..................................................................................
# driver=webdriver.Chrome()
# driver.maximize_window()
# driver.get(r'https://github.com/login')
# actions = ActionChains(driver)
# actions.key_down(Keys.CONTROL).send_keys(Keys.F5).key_up(Keys.CONTROL).perform()
# sleep(5)
#
# .....................................7th question answer..................................................................................
# driver=webdriver.Chrome()
# driver.maximize_window()
# # driver.get(r'https://www.facebook.com/login/')
# driver.get(r"https://github.com/login")
#
# input_field = driver.find_element(By.ID, "login_field")
# input_field.send_keys("This is a topic in selenium in which it has key class")
#
# # Select all, cut, and paste
# input_field.send_keys(Keys.CONTROL + "a")
# sleep(5)
# input_field.send_keys(Keys.CONTROL + "x")
# sleep(5)
# input_field.send_keys(Keys.CONTROL + "v")
# sleep(5)

# #.....................................8th question answer..................................................................................
# driver=webdriver.Chrome()
# driver.maximize_window()
#
# # driver.get(r'https://www.facebook.com/login/')
# driver.get(r"https://github.com/login")
# input_field = driver.find_element(By.ID, "login_field")
# input_field.send_keys("Delete this email in github")
# sleep(5)
#
# # Select all and press delete
# input_field.send_keys(Keys.CONTROL + "a")
# input_field.send_keys(Keys.DELETE)
# sleep(5)

# # .....................................9th question answer..................................................................................
driver=webdriver.Chrome()
driver.maximize_window()
# driver.get(r'https://www.facebook.com/login/')
driver.get(r"https://github.com/login")
input_field = driver.find_element(By.ID, "login_field")
input_field.send_keys("This is a email field ")
sleep(5)

# Move one word left
input_field.send_keys(Keys.CONTROL + Keys.ARROW_LEFT)
sleep(5)
# Move one word right
input_field.send_keys(Keys.CONTROL + Keys.ARROW_RIGHT)
sleep(5)

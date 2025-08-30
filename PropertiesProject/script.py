import configparser

from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
file =r"C:\Users\priya\PycharmProjects\PropertiesProject\login.properties"
config=configparser.ConfigParser()
config.read(file)

url=r"http://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
driver=webdriver.Chrome()
driver.get(url)
driver.maximize_window()
sleep(10)



for username in config["credentials"]:
    password=config["credentials"][username]

    try:
        driver.find_element(By.NAME, "username").send_keys(username)
        sleep(2)

        driver.find_element(By.NAME, "password").send_keys(password)
        sleep(2)

        driver.find_element(By.XPATH, '//button[@type="submit"]').click()
        sleep(2)



    except Exception as e:
        driver.find_element(By.XPATH, '//i[@class="oxd-icon bi-caret-down-fill oxd-userdropdown-icon"]').click()
        sleep(2)

        driver.find_element(By.LINK_TEXT, 'Logout').click()
        sleep(2)
driver.quit()














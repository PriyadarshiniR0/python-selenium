from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from selenium.webdriver.support.wait import WebDriverWait


driver = webdriver.Chrome()
driver.maximize_window()

# driver.get(r"https://demowebshop.tricentis.com/")
driver.get(r"https://www.instagram.com/accounts/login/")

wait=WebDriverWait(driver,30,poll_frequency=3,ignored_exceptions=[NoSuchElementException])

driver.find_element(By.ID,'pollanswers-2').click()

wait.until(ec.element_to_be_selected(driver.find_element(By.ID,'pollanswers-2')))
# 1.Write a program to add a product to  cart if the title of the webpage contains flipkart only if the add to cart button is clickable


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as ec
#
# from selenium.webdriver.support.wait import WebDriverWait
#
#
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get(r"https://www.flipkart.com/noise-crew-go-1-39-display-bt-calling-metal-strap-7-days-battery-life-smartwatch/p/itm0e03c14e438f7?pid=SMWGZW3CCRQGAWW7&lid=LSTSMWGZW3CCRQGAWW7EFOBHP&marketplace=FLIPKART&store=ajy&srno=b_1_2&otracker=browse&fm=organic&iid=en_7lZnJ9TvHeririamLd6cDy2STeLGc9ScCUwz_tG5LUmbnISgnNfQDT_BjNkQ7n-55I_Uhcf1jPTeP9Oh-NrziQ%3D%3D&ppt=browse&ppn=browse&ssid=m7bfuq6quo0000001752214447459")
#
# wait=WebDriverWait(driver,30)
# wait.until(ec.element_to_be_clickable(driver.find_element(By.XPATH,'//button[text()="Add to cart"]')))
# driver.find_element(By.XPATH,'//button[text()="Add to cart"]').click()

# 2.Write a program tom enter a text only if the title of the page is google

# from selenium import webdriver
#
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as ec
#
# from selenium.webdriver.support.wait import WebDriverWait
#
#
# driver = webdriver.Chrome()
# driver.maximize_window()
#
# driver.get(r"https://www.google.com/")
# # driver.get(r"https://demowebshop.tricentis.com/")
#
#
# wait=WebDriverWait(driver,30)
# wait.until(ec.title_contains("Google"))
# driver.find_element(By.CSS_SELECTOR,'[name="q"]').send_keys("apple")

#3.Write a program to the login to the application until the url is instagram

from selenium import webdriver

from selenium.webdriver.support import expected_conditions as ec

from selenium.webdriver.support.wait import WebDriverWait


driver = webdriver.Chrome()
driver.maximize_window()
driver.get(r"https://www.instagram.com/")

wait=WebDriverWait(driver,30)
wait.until(ec.url_matches("https://www.instagram.com/"))


# 4.Write a program to click on a radio button if the element is able to select it  in demowebshop
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as ec
#
# from selenium.webdriver.support.wait import WebDriverWait
#
#
# driver = webdriver.Chrome()
# driver.maximize_window()
#
# driver.get(r"https://demowebshop.tricentis.com/")
#
# wait=WebDriverWait(driver,30)
#
# driver.find_element(By.ID,'pollanswers-2').click()
#
# wait.until(ec.element_to_be_selected(driver.find_element(By.ID,'pollanswers-2')))









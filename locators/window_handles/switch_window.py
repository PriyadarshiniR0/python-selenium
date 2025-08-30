from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By



driver=webdriver.Chrome()

driver.get(r"https://www.facebook.com/login/")

sleep(2)

parent_window=driver.current_window_handle

driver.find_element(By.LINK_TEXT,"Meta Store").click()
sleep(2)

driver.find_element(By.LINK_TEXT,"Meta Quest").click()
sleep(2)


all_windows=driver.window_handles

for cw in all_windows:
    if cw!=parent_window:
        driver.switch_to.window(cw)
        print(f'The title of webpage is {driver.title}')
        sleep(2)
        if "Meta-Shop" in driver.title:
            driver.find_element(By.XPATH,'(//span[text()="Learn more"])[1]').click()
            sleep(10)
        sleep(2)

driver.switch_to.window(parent_window)
print('current window title is',driver.title)
sleep(2)





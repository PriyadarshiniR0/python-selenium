from selenium import webdriver


from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep
driver=webdriver.Edge()

driver.get(r"file:///C:/Users/priya/Downloads/list.html")
driver.maximize_window()
sleep(2)



select.select_by_value("United States")
sleep(2)

# select.select_by_index(3)
# sleep(2)
#
# select.select_by_visible_text("India")
# sleep(5)
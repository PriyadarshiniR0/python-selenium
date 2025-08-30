from selenium import webdriver


from selenium.webdriver.common.by import By

from time import sleep



driver=webdriver.Edge()
driver.get(r"file:///C:/Users/priya/Downloads/list.html")
driver.maximize_window()
sleep(2)
#
# listbox=driver.find_elements(By.ID,'fruits')
#
# for i in listbox:
#     print(i.text)
# sleep(2)

from selenium.webdriver.support.select import Select
listbox=driver.find_element(By.ID,"fruits")
select=Select(listbox)
options=select.options
for i in options:
    print(i.text)






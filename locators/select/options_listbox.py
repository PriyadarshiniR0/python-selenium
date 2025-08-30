from selenium import webdriver


from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep



driver=webdriver.Edge()
driver.get(r"file:///C:/Users/priya/Downloads/list.html")
driver.maximize_window()
sleep(2)

listbox=driver.find_element(By.ID,'fruits')

select=Select(listbox)


select.select_by_value("apple")
sleep(2)

select.select_by_index(1)
sleep(2)

select.select_by_visible_text("Mango")
sleep(2)


options=select.all_selected_options

for i in options:
    print(i.text)

opt=select.first_selected_option
print(opt.text)

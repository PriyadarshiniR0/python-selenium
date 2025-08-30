from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

drive=webdriver.Chrome()

drive.get(r"file:///C:/Users/priya/Downloads/list.html")

listbox=drive.find_element(By.ID,'fruits')
select=Select(listbox)

select.select_by_value("apple")
sleep(2)

select.select_by_index(1)
sleep(2)

select.select_by_visible_text("Mango")
sleep(2)

select.deselect_all()
sleep(5)

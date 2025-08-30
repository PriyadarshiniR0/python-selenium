from selenium import webdriver

from selenium.webdriver.common.by import By

from time import sleep

drive=webdriver.Chrome()
drive.get(r"https://demowebshop.tricentis.com/")

drive.maximize_window()
sleep(2)

image=drive.find_element(By.XPATH,'//img[@src="/Themes/DefaultClean/Content/images/logo.png"]')

print(image.size)
print(image.location)
print(image.rect)

book=drive.find_element(By.XPATH,'(//a[normalize-space(text())="Books"])[1]')
elect=drive.find_element(By.XPATH,'(//a[normalize-space(text())="Electronics"])[1]')
jewel=drive.find_element(By.XPATH,'(//a[normalize-space(text())="Jewelry"])[1]')

print(book.text)
print(elect.text)
print(jewel.text)
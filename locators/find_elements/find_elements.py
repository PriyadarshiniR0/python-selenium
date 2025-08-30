#1.Write a program to extract all the links present inside the Webpage
#
# from selenium import webdriver
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
#
# drive=webdriver.Edge()
# drive.get(r"https://www.facebook.com/login")
#
# drive.maximize_window()
#sleep(5)

# links=drive.find_elements(By.TAG_NAME,"a")
# print(links)
# print(len(links))

#2.Write a program to extract all the links text present inside the Webpage

# from selenium import webdriver
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
#
# drive=webdriver.Edge()
# drive.get(r"https://www.facebook.com/login")
#
# drive.maximize_window()
#
# t=drive.find_elements(By.TAG_NAME,"a")
#
# for  s in t:
#     print(s.text)
#
#
# # 3. Write a program to extract all the clickable links in the webpage.
#
# from selenium import webdriver
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
#
# drive=webdriver.Chrome()
# drive.get(r"https://www.facebook.com/login")
#
# drive.maximize_window()
# sleep(5)
#
# clinks=drive.find_elements(By.TAG_NAME,"a")
#
# for c in clinks:
#     print(c.get_attribute("href"))

# 4. Write a program to extract all the clickable links along with the link tet from the webpage

# from selenium import webdriver
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
#
# drive=webdriver.Chrome()
# drive.get(r"https://www.facebook.com/login")
#
# drive.maximize_window()
# sleep(5)
#
# clinks=drive.find_elements(By.TAG_NAME,"a")
#
# for c in clinks:
#     print(c.get_attribute("href") +c.text)

# 5. Write a program to extract all the clickable links from community poll  in the demoworkshop appln.

# from selenium import webdriver
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
#
# drive=webdriver.Chrome()
# drive.get(r"https://demowebshop.tricentis.com/")
#
# drive.maximize_window()
# sleep(5)
#
# s=drive.find_elements(By.TAG_NAME,"label")
#
# for c in s:
#     print(c.text)

# 6. Write a program to extract all the  link text from categories frame  in the demoworkshop appln.

from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By


drive=webdriver.Chrome()
drive.get(r"https://demowebshop.tricentis.com/")

drive.maximize_window()
sleep(5)

cat=drive.find_elements(By.CSS_SELECTOR,"div.block.block-category-navigation a")
for c in cat:
    print(c.text)




















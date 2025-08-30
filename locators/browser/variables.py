from time import sleep

from selenium import webdriver

drive =webdriver.Chrome()

# drive.get(r"https://www.instagram.com/accounts/login/")

drive.get(r"https://www.facebook.com/login")

drive.maximize_window()
sleep(3)

# print(drive.title)
# print('-_'*10)

# print(drive.current_url)
# print('-_'*60)

# print(drive.page_source)
# print('-_'*60)

# print(drive.session_id)
# print('-_'*60)

# print(drive.capabilities)


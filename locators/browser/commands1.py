from time import sleep

from selenium import webdriver

drive =webdriver.Chrome()

# drive.get(r"https://www.instagram.com/accounts/login/")

# drive.get(r"https://www.facebook.com/login")


drive.get(r"https://github.com/login")

drive.maximize_window()
sleep(3)


print(drive.get_window_size())
print(drive.get_window_position())
print(drive.get_window_rect())
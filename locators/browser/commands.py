from time import sleep

from selenium import webdriver


drive =webdriver.Chrome()
sleep(3)

drive.get(r"https://www.instagram.com/accounts/login/")

drive.maximize_window()
sleep(3)

# drive.minimize_window()
# sleep(3)
#
# drive.fullscreen_window()
# sleep(3)

# drive.back()
# sleep(5)
#
# drive.forward()
# sleep(5)
#
# drive.refresh()
# sleep(5)

drive.set_window_size(480,640)
sleep(5)

drive.set_window_position(100,150)
sleep(5)

drive.set_window_rect(50,50,450,550)
sleep(5)

# drive.close()
# sleep(5)
#
# drive.quit()
# sleep(5)


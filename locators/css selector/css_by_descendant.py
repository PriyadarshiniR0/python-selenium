from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
drive=webdriver.Chrome()

drive.get(r"https://www.facebook.com/login")
drive.maximize_window()

sleep(5)

#email different ways
drive.find_element(By.CSS_SELECTOR,"#loginform #email").send_keys("xyz")
sleep(5)
# drive.find_element(By.CSS_SELECTOR,"#login_form #email").send_keys("vjk")
# sleep(5)
# drive.find_element(By.CSS_SELECTOR,".login_form_container #email").send_keys("sjm")
# sleep(5)
# drive.find_element(By.CSS_SELECTOR,".login_form_container input[name='email']").send_keys("jrm")
# sleep(5)

#password different ways
drive.find_element(By.CSS_SELECTOR,"#loginform #pass").send_keys("1234")
sleep(5)
# drive.find_element(By.CSS_SELECTOR,".clearfix._5466._44mg #pass").send_keys("567")
# sleep(5)
# drive.find_element(By.CSS_SELECTOR,"._55r1._1kbt #pass").send_keys("890")
# sleep(5)

#login different ways
drive.find_element(By.CSS_SELECTOR,"#loginform #loginbutton").click()
sleep(5)


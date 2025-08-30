from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

drive=webdriver.Chrome()
drive.get(r"https://www.naukri.com/registration/createAccount?othersrcp=23531&wExp=N&utm_source=google&utm_medium=cpc&utm_campaign=Brand&gclsrc=aw.ds&gad_source=1&gad_campaignid=19863995494&gbraid=0AAAAADLp3cE_eSpuT94XLmhYej5UiZGpf&gclid=EAIaIQobChMIofjc17XSjgMVKIVLBR3o-DHQEAAYASAAEgL0NPD_BwE")

drive.maximize_window()
sleep(2)

drive.find_element(By.ID,"name").send_keys("Kim Taekook")
sleep(2)

drive.find_element(By.ID,"email").send_keys("taekook@gmail.com")
sleep(2)

drive.find_element(By.ID,'password').send_keys("Taekook")
sleep(2)

drive.find_element(By.ID,"mobile").send_keys("9876543210")
sleep(2)

file=r"C:/Users/priya/Downloads/flask.pdf"

drive.find_element(By.XPATH,'//p[contains(text(),"I have work ")]').click()
sleep(2)


upload=drive.find_element(By.XPATH,'//input[@type="file"]')
# upload.click()
upload.send_keys(file)

sleep(20)
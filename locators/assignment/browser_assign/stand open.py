from selenium import webdriver

opt=webdriver.ChromeOptions()

opt.add_experimental_option("detach",True)

driver=webdriver.Chrome(options=opt)

driver.get(r"https://www.instagram.com/accounts/login/")
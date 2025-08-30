from selenium import webdriver


from Login_Page import LoginPage
from dashboard import Dashboard

driver=webdriver.Chrome()
driver.get(r"http://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

driver.implicitly_wait(30)
driver.get_screenshot_as_file("before.jpeg")

login=LoginPage(driver)
login.username_input("Admin")
login.password_input("admin123")
login.click_login()

driver.save_screenshot("after.jpeg")


driver.get_screenshot_as_file("dash_before.jpeg")
db=Dashboard(driver)
db.dropdown()
db.logout()

driver.save_screenshot("dash_after.jpeg")




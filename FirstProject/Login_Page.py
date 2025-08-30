from selenium.webdriver.common.by import By


class LoginPage:#webpage
    def __init__(self,driver):
        self.driver=driver

        #elements as variables
    __username_tb=(By.NAME,"username")
    __password_tb=(By.NAME,"password")
    __login_btn=(By.XPATH,'//button[normalize-space(text()="Login")]')


    #actions as methods
    def username_input(self,username):
        self.driver.find_element(*self.__username_tb).send_keys(username)
    def password_input(self,password):
        self.driver.find_element(*self.__password_tb).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.__login_btn).click()



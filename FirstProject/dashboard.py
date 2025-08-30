from selenium.webdriver.common.by import By


class Dashboard:
    def __init__(self,driver):
        self.driver=driver

    __dropdown_btn=(By.XPATH,'//i[@class="oxd-icon bi-caret-down-fill oxd-userdropdown-icon"]')
    __logout_btn=(By.LINK_TEXT,"Logout")


    def dropdown(self):
        self.driver.find_element(*self.__dropdown_btn).click()

    def logout(self):
        self.driver.find_element(*self.__logout_btn).click()







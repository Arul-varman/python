from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage():
    #Locators
    txtbox_username_id="Email"
    txtbox_password_id="Password"
    button_login_xpath="//button[@type='submit' and contains(@class,'login-button')]"

    #constructor
    def __init__(self, driver):
        self.driver = driver

    #action methods
    def setUserName(self, username):
        userName=self.driver.find_element(By.ID,self.txtbox_username_id)
        userName.clear()
        userName.send_keys(username)


    def setPassword(self, pwd):
        password=self.driver.find_element(By.ID,self.txtbox_password_id)
        password.clear()
        password.send_keys(pwd)

    def clickLoginButton(self):
        self.driver.find_element(By.XPATH,self.button_login_xpath).click()



from selenium import webdriver
from LoginPageObjects import LoginPage


class TestLogin:

    def test_login(self):
        driver=webdriver.Chrome()
        driver.get("https://admin-demo.nopcommerce.com/login")
        driver.maximize_window()

        lp=LoginPage(driver)
        lp.setUserName("admin@yourstore.com")
        lp.setPassword("admin")
        lp.clickLoginButton()
        act_tittle = driver.title
        driver.close()
        assert act_tittle == "Dashboard / nopCommerce administration"
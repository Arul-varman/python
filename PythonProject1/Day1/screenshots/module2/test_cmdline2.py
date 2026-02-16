import time
from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.common import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestBrowser:

    def test_logo(self,setup):
        driver = setup
        wait = WebDriverWait(driver, 10)
        driver.get("https://opensource-demo.orangehrmlive.com")
        try:
            status=driver.find_element(By.XPATH,"//img[@alt='company-branding']").is_displayed()
            driver.close()
            assert status==True
        except:
            driver.close()
            assert status==False



    def test_login(self,setup):
        driver=setup
        wait = WebDriverWait(driver, 10)
        driver.get("https://opensource-demo.orangehrmlive.com")
        driver.maximize_window()

        # Enter username
        wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        ).send_keys("Admin")

        # Enter password
        wait.until(
            EC.visibility_of_element_located((By.NAME, "password"))
        ).send_keys("admin123")

        # Click Login
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Login']")
            )
        ).click()

        try:
            # Check Dashboard for successful login
            dashboard = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//span[normalize-space()='Dashboard']")
                )
            )

            # Assertion for VALID credentials
            assert "Admin"== "Admin"
            assert dashboard.is_displayed() is True

            # Just to SEE dashboard (not for real automation)
            time.sleep(3)

        except TimeoutException:
            # Assertion for INVALID credentials
            assert "Admin" != "Admin"

        finally:
            driver.quit()


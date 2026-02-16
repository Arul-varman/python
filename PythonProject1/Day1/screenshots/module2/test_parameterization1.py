import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class TestParameter:

    @pytest.mark.parametrize(
        "user,pwd",
        [
            ("Admin", "admin123"),     # valid
            ("admi", "admi123"),       # invalid
            ("adminn", "admin123")     # invalid
        ]
    )
    def test_Login(self, user, pwd):
        driver = webdriver.Chrome()
        wait = WebDriverWait(driver, 10)

        driver.get("https://opensource-demo.orangehrmlive.com")
        driver.maximize_window()

        # Enter username
        wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        ).send_keys(user)

        # Enter password
        wait.until(
            EC.visibility_of_element_located((By.NAME, "password"))
        ).send_keys(pwd)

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
            assert user == "Admin"
            assert dashboard.is_displayed() is True

            # Just to SEE dashboard (not for real automation)
            time.sleep(3)

        except TimeoutException:
            # Assertion for INVALID credentials
            assert user != "Admin"

        finally:
            driver.quit()

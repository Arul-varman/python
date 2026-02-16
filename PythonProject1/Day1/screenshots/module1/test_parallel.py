import time

import pytest
from selenium import webdriver
import time


class TestClass:
    def test_login_Chrome(self):
        driver = webdriver.Chrome()
        driver.maximize_window()
        time.sleep(5)
        driver.get("https://opensource-demo.orangehrmlive.com")


    def test_login_Edge(self):
        driver = webdriver.Edge()
        driver.maximize_window()
        time.sleep(5)
        driver.get("https://opensource-demo.orangehrmlive.com")

    def test_login_firefox(self):
        driver = webdriver.Firefox()
        driver.maximize_window()
        time.sleep(5)
        driver.get("https://opensource-demo.orangehrmlive.com")
        pass
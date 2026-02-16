from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")

wait = WebDriverWait(driver, 10)

# Username
driver.find_element(By.NAME, "username").send_keys("Admin")

# Password
driver.find_element(By.NAME, "password").send_keys("admin123")

# Login button
driver.find_element(By.XPATH, "//button[@type='submit']").click()
print("Successfully logged in")
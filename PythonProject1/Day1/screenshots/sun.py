from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
import requests

# Initialize the target URL
url = "https://www.firstcry.com/"
# Configure Selenium WebDriver to run in headless mode
options = Options()
options.add_argument('--headless')
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
# Start WebDriver
driver = webdriver.Chrome(options=options)
driver.get(url)
# Capture page title and HTTP status
print(f"Page Title: {driver.title}")
response = requests.get(url)
print(f"Page Status: {response.status_code}")
# Dynamic element extraction
buttons = driver.find_elements(By.TAG_NAME, "button")
links = driver.find_elements(By.TAG_NAME, "a")
input_boxes = driver.find_elements(By.TAG_NAME, "input")
images = driver.find_elements(By.TAG_NAME, "img")
forms = driver.find_elements(By.TAG_NAME, "form")
dropdowns = driver.find_elements(By.TAG_NAME, "select")
# Summary of detected elements
print(f"Total buttons: {len(buttons)}")
print(f"Total links: {len(links)}")
print(f"Total input boxes: {len(input_boxes)}")
print(f"Total images: {len(images)}")
print(f"Total forms: {len(forms)}")
print(f"Total dropdowns: {len(dropdowns)}")
# Test buttons for visibility and clickability
for idx, button in enumerate(buttons):
    try:
        if button.is_displayed() and button.is_enabled():
            print(f"Button {idx + 1} is clickable.")
        else:
            print(f"Button {idx + 1} is not clickable.")
    except Exception as e:
        print(f"Error testing button {idx + 1}: {e}")
# Test links for broken URLs
for idx, link in enumerate(links):
    try:
        href = link.get_attribute("href")
        if href:
            link_response = requests.head(href)
            if link_response.status_code != 200:
                print(f"Broken link detected: {href}")
    except Exception as e:
        print(f"Error testing link {idx + 1}: {e}")
# Test input boxes
for idx, input_box in enumerate(input_boxes):
    try:
        if input_box.is_enabled():
            input_box.send_keys("Test Input")
            print(f"Input box {idx + 1} is functional.")
    except Exception as e:
        print(f"Error testing input box {idx + 1}: {e}")
# Capture and analyze browser console errors
logs = driver.get_log("browser")
for log in logs:
    print(f"Console log: {log}")
# Take a screenshot for documentation
driver.save_screenshot("screenshot.png")
# Quit the driver
driver.quit()

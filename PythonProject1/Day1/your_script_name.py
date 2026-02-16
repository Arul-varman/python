import os
import time
import datetime
import json
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

# --- Configuration ---
CONFIG = {
    "browser": "chrome",  # "chrome" or "edge"
    "implicit_wait": 10,
    "screenshot_dir": "./screenshots",
    "log_file": "./test_log.txt"
}

# --- Logging Setup ---
logging.basicConfig(
    filename=CONFIG["log_file"],
    filemode='w',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

# --- Planner ---
class TestPlanner:
    def __init__(self, test_objective):
        self.test_objective = test_objective

    def plan_steps(self):
        if 'login' in self.test_objective.lower():
            return [
                {'action': 'open', 'url': 'https://www.amazon.in'},
                {'action': 'click', 'locator': {'type': 'id', 'value': 'nav-link-accountList'}},
                {'action': 'type', 'locator': {'type': 'id', 'value': 'ap_email'}, 'text': '<username>'},
                {'action': 'click', 'locator': {'type': 'id', 'value': 'continue'}},
                {'action': 'type', 'locator': {'type': 'id', 'value': 'ap_password'}, 'text': '<password>'},
                {'action': 'click', 'locator': {'type': 'id', 'value': 'signInSubmit'}},
                {'action': 'validate', 'validate': {'type': 'url_contains', 'value': 'your-account'}},
            ]
        return []

# --- Smart Locator ---
class SmartLocator:
    def locate(self, driver, locator, retries=3):
        for attempt in range(retries):
            try:
                if locator['type'] == 'id':
                    return driver.find_element(By.ID, locator['value'])
                elif locator['type'] == 'css':
                    return driver.find_element(By.CSS_SELECTOR, locator['value'])
                elif locator['type'] == 'xpath':
                    return driver.find_element(By.XPATH, locator['value'])
            except NoSuchElementException:
                time.sleep(1)
        raise NoSuchElementException(f"Element not found: {locator}")

# --- Validator ---
class Validator:
    def __init__(self, driver):
        self.driver = driver

    def validate(self, validate_step):
        if validate_step['type'] == 'url_contains':
            return validate_step['value'] in self.driver.current_url
        return False

# --- Error Handler ---
class ErrorHandler:
    def handle_error(self, error, step, driver=None):
        print(f"Error in step {step}: {error}")
        if driver:
            screenshot_path = f"screenshots/error_{step['action']}.png"
            driver.save_screenshot(screenshot_path)

# --- Reporter ---
class Reporter:
    def __init__(self):
        self.report = {'steps': [], 'errors': [], 'validations': [], 'start_time': None, 'end_time': None}

    def start_report(self, test_objective):
        self.report['test_objective'] = test_objective
        self.report['start_time'] = datetime.datetime.now().isoformat()

    def log_step(self, step, result):
        self.report['steps'].append({'step': step, 'result': result})

    def log_error(self, step, error):
        self.report['errors'].append({'step': step, 'error': error})

    def log_validation(self, step, result):
        self.report['validations'].append({'step': step, 'result': result})

    def finalize_report(self):
        self.report['end_time'] = datetime.datetime.now().isoformat()
        if not os.path.exists('screenshots'):
            os.makedirs('screenshots')
        with open('test_report.json', 'w') as f:
            json.dump(self.report, f, indent=4)
        print("Test report generated: test_report.json")

# --- Driver Manager ---
class DriverManager:
    def __init__(self, config):
        self.config = config
        self.driver = None

    def start(self):
        if self.config["browser"].lower() == "chrome":
            service = ChromeService(ChromeDriverManager().install())
            options = webdriver.ChromeOptions()
            options.add_argument('--start-maximized')
            self.driver = webdriver.Chrome(service=service, options=options)

        elif self.config["browser"].lower() == "edge":
            service = EdgeService(EdgeChromiumDriverManager().install())
            options = webdriver.EdgeOptions()
            options.add_argument('--start-maximized')
            self.driver = webdriver.Edge(service=service, options=options)
        else:
            raise ValueError("Unsupported browser")

        self.driver.implicitly_wait(self.config["implicit_wait"])
        return self.driver

    def quit(self):
        if self.driver:
            self.driver.quit()

# --- Action Executor ---
class ActionExecutor:
    def __init__(self, driver, smart_locator, error_handler, reporter):
        self.driver = driver
        self.smart_locator = smart_locator
        self.error_handler = error_handler
        self.reporter = reporter

    def execute_step(self, step):
        try:
            action = step['action']
            if action == 'open':
                self.driver.get(step['url'])
                return 'Opened URL'
            elif action == 'click':
                element = self.smart_locator.locate(self.driver, step['locator'])
                element.click()
                return 'Clicked element'
            elif action == 'type':
                element = self.smart_locator.locate(self.driver, step['locator'])
                element.clear()
                element.send_keys(step['text'])
                return f"Typed '{step['text']}'"
            elif action == 'validate':
                return 'Validation step'
            time.sleep(1)
        except Exception as e:
            self.error_handler.handle_error(e, step, self.driver)
            raise e

# --- Autonomous Test Agent ---
class AutonomousTestAgent:
    def __init__(self, test_objective):
        self.planner = TestPlanner(test_objective)
        self.driver_manager = DriverManager(CONFIG)
        driver = self.driver_manager.start()
        self.smart_locator = SmartLocator()
        self.validator = Validator(driver)
        self.error_handler = ErrorHandler()
        self.reporter = Reporter()
        self.action_executor = ActionExecutor(driver, self.smart_locator, self.error_handler, self.reporter)
        self.driver = driver
        self.test_steps = self.planner.plan_steps()

    def run(self):
        self.reporter.start_report(self.planner.test_objective)
        for step in self.test_steps:
            try:
                result = self.action_executor.execute_step(step)
                self.reporter.log_step(step, result)
                if 'validate' in step:
                    validation_result = self.validator.validate(step['validate'])
                    self.reporter.log_validation(step, validation_result)
            except Exception as e:
                self.reporter.log_error(step, str(e))
        self.reporter.finalize_report()
        self.driver_manager.quit()

# --- Main Execution ---
if __name__ == "__main__":
    test_objective = "Test login flow on https://www.amazon.in"
    agent = AutonomousTestAgent(test_objective)
    agent.run()

import html

import pytest
from selenium import webdriver

@pytest.fixture
def setup(browser):

    if browser == "Chrome":
        driver = webdriver.Chrome()
    elif browser == "Firefox":
        driver = webdriver.Firefox()
    elif browser == "Edge":
        driver = webdriver.Edge()
    else:
        raise ValueError(f"Browser '{browser}' is not supported")

    return driver

def pytest_addoption(parser):
        parser.addoption("--browser",default="Chrome")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")






@pytest.mark.optionalhook
def pytest_metadata(metadata):
    # Remove unwanted default entries
    metadata.pop("Platform", None)
    metadata.pop("Plugins", None)

    # Add your custom entries
    metadata["Project Name"] = "OrangeHRM"
    metadata["Tester"] = "Arul"




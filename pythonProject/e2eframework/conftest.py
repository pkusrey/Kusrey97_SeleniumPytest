import pytest
from selenium import webdriver

driver = None

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",  # option name
        action="store",  # how the value is stored
        default="chrome",  # default value
        help="browser selection"
    )


@pytest.fixture(scope="function")

def browser_instance(request):
    global driver
    browser_name =  request.config.getOptions("browser_name")
    if browser_name == "chrome":
        driver = webdriver.Chrome()

    elif browser_name == "firefox":
        driver = webdriver.firefox

    yield driver
    driver.close()


def cature_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)
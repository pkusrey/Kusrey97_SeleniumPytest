import pytest
from selenium import webdriver


@pytest.fixture()
def android_driver():
    # caps = UIAutomator2Options.load_capabilites({
    #     "deviceName" : "Samsung s21 ultra 5g"
    # })
    # driver = webdriver.Remote("url", options = caps)
    data = {"username": "password"}
    yield data

    # yield
    # driver.close()


def test_sample(android_driver):
    assert android_driver["username"] == "password"
    print("executed")

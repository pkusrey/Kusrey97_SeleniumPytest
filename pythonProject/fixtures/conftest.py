import pytest


@pytest.fixture
def setup():
    print("this is setup method")

    yield
    print("closing the driver")


@pytest.fixture()
def dataLoad():
    print("data loaded")
    return ["piyush" , "kusrey" , "pkysrey2@gmail.com"]

@pytest.fixture(params=[("chrome", "piyush") , "firefox" , "IE"])
def crossBrowser(request):
    return request.param


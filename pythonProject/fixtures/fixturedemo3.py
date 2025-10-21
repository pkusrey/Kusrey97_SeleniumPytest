import pytest


@pytest.mark.usefixtures("crossBrowser")
class  TestExample:

    def test_Browser(self, crossBrowser):
        print(crossBrowser)

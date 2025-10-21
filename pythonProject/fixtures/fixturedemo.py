import pytest

from fixtures.conftest import setup

@pytest.mark.usefixtures("setup")
class TestExample:
    def test_demoprogram1(self):
        print("demo1 program")

    # def test_demoprogram2(self):
    #     print("demo2 program")
    #
    # def test_demoprogram3(self):
    #     print("demo3 program")
    #
    # def test_demoprogram4(self):
    #     print("demo4 program")


    


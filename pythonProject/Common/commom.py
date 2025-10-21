import json
import os

project_root = os.path.dirname(os.path.abspath(__file__))

# Join dynamically


class Common:
    global data

    def __init__(self, driver):
        self.driver= driver


    def TestData(self, key):
        try:
            configpath = os.path.join(project_root, "TestData.json")
            # configpath = "C:\\Users\\pkusr\\PycharmProjects\\pythonProject\\TestData.json"
            with open(configpath , 'r') as f:
                test_data = json.load(f)
                data = test_data[key]
                return data
        except Exception as e:
            print(e, "File Not Found")

    def getTitle(self):
        return self.driver.title



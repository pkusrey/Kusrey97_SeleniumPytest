class Baseclass:
    def hello_world(self):
        print("hello python form base")

class Childclass(Baseclass):
    def hello_world(self):
        # Baseclass.hello_world(self)
        super().hello_world()
        print("hello python form child")

obj = Childclass()
obj.hello_world()
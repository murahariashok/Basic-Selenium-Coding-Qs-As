from  abc import ABC , abstractmethod
class Vehicle:

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("start the car")

obj = Car()
obj.start()
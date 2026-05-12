from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def move(self):
        pass

class Car(Vehicle):

    def move(self):
        print("Car is moving on road")

class Boat(Vehicle):

    def move(self):
        print("Boat is moving on water")

class Plane(Vehicle):

    def move(self):
        print("Plane is flying in sky")

v1 = Car()
v2 = Boat()
v3 = Plane()

v1.move()
v2.move()
v3.move()
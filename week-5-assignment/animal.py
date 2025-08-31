


class Animal:
    def __init__(self, species, color, age):
        self._species = species  # Encapsulated attribute
        self._color = color
        self._age = age
    
    def make_sound(self):
        return "Some generic animal sound"

class Pig(Animal):
    def __init__(self, color, age):
        super().__init__("Pig", color, age)
    
  
    def make_sound(self):
        return f"A {self._color}, {self._age}-month-old pig says: Oink! Oink!"

pig = Pig("white", 5)
print(pig.make_sound())




#question two

class Car:
    def move(self):
       return "Driving"

class Plane:
    def move(self):
        return "Flying "

class Boat:
    def move(self):
       return "Sailing "


for vehicles in [Car(), Plane(), Boat()]: 
    print (vehicles.move())



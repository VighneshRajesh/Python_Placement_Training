class Dog:
    def __init__(self):
        self.name = "Dog"

    def sound(self):
        print("Bow Bow")

    def eat(self):
        print("Dog is eating")
class Cat(Dog):
    def __init__(self):
        super().__init__()
        self.name = "Cat"

    def sound(self):
        print("Meow Meow")
#Instance
d=Cat()
d.eat()
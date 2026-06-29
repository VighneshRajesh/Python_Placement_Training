class Dog:
    def sound(self):
        print("BOW BOW")

    def eat(self):
        print("Dog is Eating")

class Cat(Dog):
    def sound(self):
        print("MEOW MEOW")

# Instance
d = Cat()
d.eat()
d.sound()
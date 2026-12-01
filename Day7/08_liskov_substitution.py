class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

def make_sound(animal):
    animal.sound()

d = Dog()
make_sound(d)
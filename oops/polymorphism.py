class Animal:
    def speak(self):
        return "Animal Speak"
    
class Cat(Animal):
    def speak(self):
        return "Meow Meow"
    
class Duck(Animal):
    def speak(self):
        return "Quak Quak"

class Whale:
    def speak(self):
        return "Owww"
    
animal1 = Animal()
print(animal1.speak())
cat1 = Cat()
print(cat1.speak())
duck1 = Duck()
print(duck1.speak())
whale1 = Whale()
print(whale1.speak())



print(len([5,6,5,4]))
print(len("hamza"))
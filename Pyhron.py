class creature:
    def __init__  (self, name, age):
     self.name = name
     self.age = age
class Cat(creature):
  def info(self):
    print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")

class Dog(creature):
  def info(self):
       print(f"I am a dog. My name is {self.name}. I am {self.age} years old.")

Dog = Dog("Vasya", 3)
Cat = Cat("Fedya", 2)

print(Dog.info())
print(Cat.info())
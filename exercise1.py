class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return "Woof! Woof!"

    def celeBrate_birthday(self):
        self.age += 1
        return f"Happy Birthday, {self.name}! is now {self.age} years old."

    def get_info(self):
        return f"{self.name} is {self.age} years old."

# Example usage:
my_dog = Dog("Troy", 3)
print(my_dog.bark())  
print(my_dog.celeBrate_birthday())
print(my_dog.get_info())  

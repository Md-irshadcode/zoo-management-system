class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def speak(self):
        return f"{self.name} makes a sound."

    def __str__(self):
        return f"{self.name} ({self.species})"


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "Dog")

    def speak(self):
        return f"{self.name} says Bark!"


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Cat")

    def speak(self):
        return f"{self.name} says Meow!"


class Bird(Animal):
    def __init__(self, name):
        super().__init__(name, "Bird")

    def speak(self):
        return f"{self.name} says Tweet!"


class Zoo:
    def __init__(self, name):
        self.name = name
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        print(f"{animal} has been added to {self.name}.")

    def show_animals(self):
        print(f"Animals in {self.name}:")
        for animal in self.animals:
            print(f"- {animal} -> {animal.speak()}")


if __name__ == "__main__":
    my_zoo = Zoo("City Zoo")

    dog = Dog("Buddy")
    cat = Cat("Whiskers")
    bird = Bird("Tweety")

    my_zoo.add_animal(dog)
    my_zoo.add_animal(cat)
    my_zoo.add_animal(bird)

    my_zoo.show_animals()

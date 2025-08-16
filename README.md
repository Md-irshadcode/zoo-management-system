# Zoo Management System

A simple Python-based Zoo Management System that demonstrates object-oriented programming concepts.

## Features

- Animal management with different species (Dogs, Cats, Birds)
- Zoo class to manage collections of animals
- Object-oriented design with inheritance
- Interactive animal behavior simulation

## Classes

### Animal (Base Class)
- Base class for all animals
- Properties: name, species
- Methods: speak(), __str__()

### Dog, Cat, Bird (Derived Classes)
- Inherit from Animal class
- Each has unique speaking behavior
- Specialized implementations of speak() method

### Zoo
- Manages a collection of animals
- Methods to add animals and display all animals
- Shows each animal with their unique sounds

## Usage

Run the program:
```bash
python zoo_management_system.py
```

The program will create a sample zoo with different animals and demonstrate their behaviors.

## Example Output

```
Buddy (Dog) has been added to City Zoo.
Whiskers (Cat) has been added to City Zoo.
Tweety (Bird) has been added to City Zoo.

Animals in City Zoo:
- Buddy (Dog) -> Buddy says Bark!
- Whiskers (Cat) -> Whiskers says Meow!
- Tweety (Bird) -> Tweety says Tweet!
```

## Requirements

- Python 3.6 or higher

## Author

Created as a demonstration of object-oriented programming in Python.

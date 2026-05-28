# Block 0 - Introduction to Object-Oriented Programming
from flask import Blueprint, render_template

# --- Clases ---
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_information(self):
        return {"name": self.name, "age": self.age}

# --- Funciones de ejercicios ---
def exercise_1():
    library_classes = [
        "Book",
        "User",
        "Loan",
        "Author",
        "Category"
    ]
    return library_classes

def exercise_2():
    person1 = Person("Marlon", 20)
    person2 = Person("Damara", 19)
    person3 = Person("Rosa", 22)

    people = [person1, person2, person3]
    result = []
    for person in people:
        result.append(person.show_information())
    return result

def exercise_3():
    explanation = """
    Class:
    A class is a blueprint or template used to create objects.

    Object:
    An object is an instance created from a class.
    Objects contain their own data and behaviors.
    """
    return explanation

# --- Rutas Flask ---
block0 = Blueprint('block0', __name__)

@block0.route('/blocks/block_0')
def ruta_block0():
    return render_template('blocks/block_0.html')

@block0.route('/Exercises/block_0/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_0/exercise_1.html', clases=data)

@block0.route('/Exercises/block_0/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_0/exercise_2.html', personas=data)

@block0.route('/Exercises/block_0/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_0/exercise_3.html', texto=data)

@block0.route('/Games/game_0')
def ruta_game_0():
    return render_template('Games/game_0.html')
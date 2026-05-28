# Block 1 - Constructor (__init__)
from flask import Blueprint, render_template

# --- Clases ---
class Product:
    def __init__(self, code, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.code  = code
        self.name  = name
        self.price = price

    def show_information(self):
        return {"code": self.code, "name": self.name, "price": self.price}


class Student:
    def __init__(self, name, grades=None):
        self.name = name
        if grades is None:
            self.grades = []
        else:
            self.grades = grades

    @classmethod
    def from_dictionary(cls, data):
        return cls(data["name"], data["grades"])

    def show_information(self):
        return {"student": self.name, "grades": self.grades}


# --- Funciones de ejercicios ---
def exercise_1():
    product1 = Product("P001", "Laptop", 900)
    product2 = Product("P002", "Mouse", 25)

    result = []
    result.append(product1.show_information())
    result.append(product2.show_information())
    return result

def exercise_2():
    try:
        product = Product("P003", "Keyboard", -50)
    except ValueError as error:
        return {                                  
            "message": "Validation to ensure the price is not negative",
            "error": str(error)
        }

def exercise_3():
    student = Student("Marlon")
    return student.show_information()            

def exercise_4():
    data = {
        "name": "Nicole",
        "grades": [90, 85, 100]
    }
    student = Student.from_dictionary(data)
    return {                                      
        "description": "Student created from dictionary using @classmethod",
        "data": student.show_information()
    }


# --- Rutas Flask ---
block1 = Blueprint('block1', __name__)

@block1.route('/blocks/block_1')
def ruta_block1():
    return render_template('blocks/block_1.html')

@block1.route('/Exercises/block_1/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_1/exercise_1.html', productos=data)

@block1.route('/Exercises/block_1/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_1/exercise_2.html', resultado=data)

@block1.route('/Exercises/block_1/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_1/exercise_3.html', estudiante=data)

@block1.route('/Exercises/block_1/exercise_4')
def ruta_ejercicio_4():
    data = exercise_4()
    return render_template('Exercises/block_1/exercise_4.html', resultado=data)

@block1.route('/Games/game_1')
def ruta_game_1():
    return render_template('Games/game_1.html')
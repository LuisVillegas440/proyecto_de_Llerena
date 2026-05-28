# Block 2 - Variables and Data Types
from flask import Blueprint, render_template
from typing import List, Tuple, Dict, Any

# --- Clases ---
class DataExample:
    def show_data(self):
        text   = "Hello World"
        fruits = ["Apple", "Orange", "Strawberry", "Mango"]
        student = {
            "name":   "Marlon",
            "age":    "20",
            "career": "Software Engineering"
        }
        return {
            "first_character": text[0],
            "last_fruit":      fruits[-1],
            "student_name":    student["name"]
        }


# --- Funciones de ejercicios ---
def exercise_1():
    integer_number: int       = 10
    decimal_number: float     = 3.1416 
    text:           str       = "Hello Python"
    is_active:      bool      = True
    empty_value               = None

    number_list: List[Any]    = [1, 2, 3, "Hello", True]
    data_tuple:  Tuple        = (100, "cat", 5.7)
    person_dict: Dict[str, Any] = {"name": "Luke", "age": 15}
    unique_numbers: set       = {1, 2, 3, 4, 5}

    return {
        "integer":    integer_number,
        "float":      decimal_number,
        "string":     text,
        "boolean":    is_active,
        "none_value": empty_value,
        "list":       number_list,
        "tuple":      data_tuple,
        "dictionary": person_dict,
        "set":        list(unique_numbers) 
    }

def exercise_2():
    numbers = [10, 20, 30, 40, 50]
    return {
        "first_element": numbers[0],
        "last_element":  numbers[-1],
        "slicing_1_4":   numbers[1:4]
    }

def exercise_3():
    example = DataExample()
    return example.show_data()


# --- Rutas Flask ---
block2 = Blueprint('block2', __name__)

@block2.route('/blocks/block_2')
def ruta_block2():
    return render_template('blocks/block_2.html')

@block2.route('/Exercises/block_2/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_2/exercise_1.html', tipos=data)

@block2.route('/Exercises/block_2/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_2/exercise_2.html', resultado=data)

@block2.route('/Exercises/block_2/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_2/exercise_3.html', resultado=data)

@block2.route('/Games/game_2')
def ruta_game_2():
    return render_template('Games/game_2.html')

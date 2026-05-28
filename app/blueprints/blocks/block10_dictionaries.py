# Block 10 - Dictionaries
from flask import Blueprint, render_template

def exercise_1():
    person = {"Name": "Marlon", "Age": 20, "City": "Quito"}
    return {
        "name_bracket": person["Name"],
        "age_get":      person.get("Age"),
        "phone_get":    person.get("phone", "Not found")
    }

def exercise_2():
    student = {"name": "Nicole", "career": "Software", "semester": 3}
    result  = []
    for key, value in student.items():
        result.append(f"{key}: {value}")
    return result

def exercise_3():
    original      = {"a": 1}
    reference     = original
    real_copy     = original.copy()
    reference["b"] = 2
    explanation   = [
        "reference_copy modifies original_data — same object in memory.",
        "Use .copy() to create an independent dictionary."
    ]
    return {
        "original_data":  original,
        "reference_copy": reference,
        "real_copy":      real_copy,
        "explanation":    explanation
    }

block10 = Blueprint('block10', __name__)

@block10.route('/blocks/block_10')
def ruta_block10():
    return render_template('blocks/block_10.html')

@block10.route('/Exercises/block_10/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_10/exercise_1.html', resultado=exercise_1())

@block10.route('/Exercises/block_10/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_10/exercise_2.html', resultado=exercise_2())

@block10.route('/Exercises/block_10/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_10/exercise_3.html', resultado=exercise_3())

@block10.route('/Games/game_10')
def ruta_game_10():
    return render_template('Games/game_10.html')

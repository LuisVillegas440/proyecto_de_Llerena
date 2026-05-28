# Block 14 - Unpacking
from flask import Blueprint, render_template

def multiply(a, b, c):
    return a * b * c

def exercise_1():
    first, *middle, last = (10, 20, 30, 40)
    return {"first": first, "middle": middle, "last": last}

def exercise_2():
    numbers = [2, 3, 4]
    result  = multiply(*numbers)
    return {"numbers": numbers, "result": result}

def exercise_3():
    dict_1   = {"name": "Marlon"}
    dict_2   = {"age": 20}
    combined = {**dict_1, **dict_2}
    explanation = [
        "** unpacks each dictionary into key-value pairs.",
        "A new dictionary is created — originals are not modified."
    ]
    return {
        "dict_1":      dict_1,
        "dict_2":      dict_2,
        "combined":    combined,
        "explanation": explanation
    }

block14 = Blueprint('block14', __name__)

@block14.route('/blocks/block_14')
def ruta_block14():
    return render_template('blocks/block_14.html')

@block14.route('/Exercises/block_14/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_14/exercise_1.html', resultado=exercise_1())

@block14.route('/Exercises/block_14/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_14/exercise_2.html', resultado=exercise_2())

@block14.route('/Exercises/block_14/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_14/exercise_3.html', resultado=exercise_3())

@block14.route('/Games/game_14')
def ruta_game_14():
    return render_template('Games/game_14.html')

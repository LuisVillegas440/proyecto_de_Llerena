# Block 7 - Functions
from flask import Blueprint, render_template

# --- Funciones auxiliares ---
def double_number(number):
    return number * 2

def sum_numbers(*numbers):
    return sum(numbers)

def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)


# --- Funciones de ejercicios ---
def exercise_1(number=7):
    result = double_number(number)
    return {"number": number, "double": result}

def exercise_2():
    result = sum_numbers(10, 20, 30, 40)
    return {"numbers": [10, 20, 30, 40], "total_sum": result}

def exercise_3(number=5):
    result = factorial(number)
    return {"number": number, "factorial": result}


# --- Rutas Flask ---
block7 = Blueprint('block7', __name__)

@block7.route('/blocks/block_7')
def ruta_block7():
    return render_template('blocks/block_7.html')

@block7.route('/Exercises/block_7/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_7/exercise_1.html', resultado=data)

@block7.route('/Exercises/block_7/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_7/exercise_2.html', resultado=data)

@block7.route('/Exercises/block_7/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_7/exercise_3.html', resultado=data)

@block7.route('/Games/game_7')
def ruta_game_7():
    return render_template('Games/game_7.html')

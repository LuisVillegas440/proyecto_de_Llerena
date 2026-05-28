# Block 12 - Exceptions
from flask import Blueprint, render_template

def exercise_1():
    # Simula conversión inválida
    try:
        number = int("abc")
        return {"number": number}
    except ValueError:
        return {
            "input":   "abc",
            "error":   "ValueError: invalid literal for int()",
            "message": "input() always returns str — always cast with int() or float()"
        }

def exercise_2():
    numbers = [10, 20, 30]
    try:
        return {"result": numbers[5]}
    except IndexError:
        return {
            "list":    numbers,
            "index":   5,
            "error":   "IndexError: list index out of range",
            "message": f"List has {len(numbers)} elements — valid indices: 0 to {len(numbers)-1}"
        }

def exercise_3():
    # Simula división por cero
    try:
        result = 10 / 0
        return {"result": result}
    except ZeroDivisionError:
        return {
            "operation": "10 / 0",
            "error":     "ZeroDivisionError: division by zero",
            "message":   "Always validate the divisor before dividing."
        }

block12 = Blueprint('block12', __name__)

@block12.route('/blocks/block_12')
def ruta_block12():
    return render_template('blocks/block_12.html')

@block12.route('/Exercises/block_12/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_12/exercise_1.html', resultado=exercise_1())

@block12.route('/Exercises/block_12/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_12/exercise_2.html', resultado=exercise_2())

@block12.route('/Exercises/block_12/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_12/exercise_3.html', resultado=exercise_3())

@block12.route('/Games/game_12')
def ruta_game_12():
    return render_template('Games/game_12.html')

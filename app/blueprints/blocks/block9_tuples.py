# Block 9 - Tuples
from flask import Blueprint, render_template

def exercise_1():
    numbers = (10, 20, 30, 40)
    try:
        numbers[0] = 100
    except TypeError as error:
        return {
            "original": list(numbers),
            "error":    str(error),
            "message":  "Tuples are immutable — cannot be modified after creation."
        }

def exercise_2():
    a, b, *rest = (100, 200, 300, 400)
    return {"a": a, "b": b, "rest": rest}

def exercise_3():
    coordinates = [(1, 2), (3, 4), (5, 6)]
    result = []
    for x, y in coordinates:
        result.append({"x": x, "y": y})
    return result


block9 = Blueprint('block9', __name__)

@block9.route('/blocks/block_9')
def ruta_block9():
    return render_template('blocks/block_9.html')

@block9.route('/Exercises/block_9/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_9/exercise_1.html', resultado=exercise_1())

@block9.route('/Exercises/block_9/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_9/exercise_2.html', resultado=exercise_2())

@block9.route('/Exercises/block_9/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_9/exercise_3.html', coordenadas=exercise_3())

@block9.route('/Games/game_9')
def ruta_game_9():
    return render_template('Games/game_9.html')

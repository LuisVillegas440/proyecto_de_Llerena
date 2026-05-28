# Block 15 - Higher Order Functions
from flask import Blueprint, render_template
from functools import reduce

def exercise_1():
    numbers   = [2, 4, 6]
    result    = list(map(lambda x: x + 1, numbers))
    return {"original": numbers, "incremented": result}

def exercise_2():
    numbers = [1, 2, 3, 4, 5]
    result  = list(filter(lambda x: x > 3, numbers))
    return {"original": numbers, "filtered": result}

def exercise_3():
    numbers = [1, 2, 3, 4]
    result  = reduce(lambda x, y: x * y, numbers)
    return {"numbers": numbers, "multiplication_result": result}

block15 = Blueprint('block15', __name__)

@block15.route('/blocks/block_15')
def ruta_block15():
    return render_template('blocks/block_15.html')

@block15.route('/Exercises/block_15/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_15/exercise_1.html', resultado=exercise_1())

@block15.route('/Exercises/block_15/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_15/exercise_2.html', resultado=exercise_2())

@block15.route('/Exercises/block_15/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_15/exercise_3.html', resultado=exercise_3())

@block15.route('/Games/game_15')
def ruta_game_15():
    return render_template('Games/game_15.html')

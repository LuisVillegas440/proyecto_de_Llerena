# Block 6 - Loops
from flask import Blueprint, render_template

# --- Funciones de ejercicios ---
def exercise_1():
    numbers = []
    counter = 1
    while counter <= 10:
        numbers.append(counter)
        counter += 1
    return numbers

def exercise_2():
    fruits = ["Apple", "Banana", "Orange", "Mango"]
    result = []
    for index, fruit in enumerate(fruits):
        result.append({"index": index, "fruit": fruit})
    return result

def exercise_3():
    even_squares = [n ** 2 for n in range(1, 11) if n % 2 == 0]
    return {"even_squares": even_squares}


# --- Rutas Flask ---
block6 = Blueprint('block6', __name__)

@block6.route('/blocks/block_6')
def ruta_block6():
    return render_template('blocks/block_6.html')

@block6.route('/Exercises/block_6/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_6/exercise_1.html', numeros=data)

@block6.route('/Exercises/block_6/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_6/exercise_2.html', frutas=data)

@block6.route('/Exercises/block_6/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_6/exercise_3.html', resultado=data)

@block6.route('/Games/game_6')
def ruta_game_6():
    return render_template('Games/game_6.html')
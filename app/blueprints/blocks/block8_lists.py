# Block 8 - Lists
from flask import Blueprint, render_template

# --- Funciones de ejercicios ---
def exercise_1():
    numbers = []
    numbers.append(30)
    numbers.append(15)
    numbers.append(45)

    original_list = numbers.copy()
    numbers.sort()

    return {"original_list": original_list, "sorted_list": numbers}

def exercise_2():
    numbers = [5, 3, 8, 1, 9, 3]
    return {
        "list":    numbers,
        "sum":     sum(numbers),
        "maximum": max(numbers),
        "minimum": min(numbers)
    }

def exercise_3():
    original_list  = [1, 2, 3]
    reference_copy = original_list
    real_copy      = original_list.copy()
    reference_copy.append(4)

    explanation = [
        "reference_copy and original_list point to the SAME object in memory.",
        "Appending to reference_copy also changes original_list.",
        "real_copy uses .copy() — creates an independent object, stays unchanged."
    ]
    return {
        "original_list":  original_list,
        "reference_copy": reference_copy,
        "real_copy":      real_copy,
        "explanation":    explanation
    }


# --- Rutas Flask ---
block8 = Blueprint('block8', __name__)

@block8.route('/blocks/block_8')
def ruta_block8():
    return render_template('blocks/block_8.html')

@block8.route('/Exercises/block_8/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_8/exercise_1.html', resultado=data)

@block8.route('/Exercises/block_8/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_8/exercise_2.html', resultado=data)

@block8.route('/Exercises/block_8/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_8/exercise_3.html', resultado=data)

@block8.route('/Games/game_8')
def ruta_game_8():
    return render_template('Games/game_8.html')

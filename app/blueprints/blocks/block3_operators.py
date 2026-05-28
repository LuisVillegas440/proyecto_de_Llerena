# Block 3 - Operators
from flask import Blueprint, render_template

# --- Funciones de ejercicios ---
def exercise_1():
    a = 20
    b = 4
    return {
        "a + b":  a + b,
        "a - b":  a - b,
        "a * b":  a * b,
        "a / b":  a / b,
        "a // b": a // b,
        "a % b":  a % b,
        "a ** b": a ** b
    }

def exercise_2():
    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    list_c = list_a
    return {
        "list_a == list_b": list_a == list_b,
        "list_a is list_b": list_a is list_b,
        "list_a is list_c": list_a is list_c
    }

def exercise_3():
    result = 2 + 1 * 2 % 2 + (2 ** 1) // 2
    explanation = [
        "1. 2 ** 1 = 2  → potencia primero",
        "2. 1 * 2  = 2  → multiplicación",
        "3. 2 % 2  = 0  → módulo",
        "4. 2 // 2 = 1  → división entera",
        "5. 2 + 0 + 1 = 3 → sumas finales"
    ]
    return {"result": result, "evaluation_order": explanation}


# --- Rutas Flask ---
block3 = Blueprint('block3', __name__)

@block3.route('/blocks/block_3')
def ruta_block3():
    return render_template('blocks/block_3.html')

@block3.route('/Exercises/block_3/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_3/exercise_1.html', resultado=data)

@block3.route('/Exercises/block_3/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_3/exercise_2.html', resultado=data)

@block3.route('/Exercises/block_3/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_3/exercise_3.html', resultado=data)

@block3.route('/Games/game_3')
def ruta_game_3():
    return render_template('Games/game_3.html')

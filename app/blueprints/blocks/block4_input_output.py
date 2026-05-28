# Block 4 - Input and Output
# Nota: input() no funciona en Flask — los datos se pasan desde el HTML
from flask import Blueprint, render_template

# --- Funciones de ejercicios ---
def exercise_1():
    # Simulado con datos fijos — el usuario ingresará datos desde un formulario
    name = "Daniel"
    age  = 20
    return {"greeting": f"Hello {name}, you are {age} years old."}

def exercise_2():
    number_1 = 15.5
    number_2 = 4.5
    total    = number_1 + number_2
    average  = total / 2
    return {"number_1": number_1, "number_2": number_2,
            "sum": total, "average": average}

def exercise_3():
    number = "20"
    result = number + "5"
    explanation = [
        "input() always returns a string.",
        f"'20' + '5' = '{result}'  ← string concatenation, not addition",
        "To add as numbers: int(input()) + 5 = 25"
    ]
    return {"result": result, "explanation": explanation}


# --- Rutas Flask ---
block4 = Blueprint('block4', __name__)

@block4.route('/blocks/block_4')
def ruta_block4():
    return render_template('blocks/block_4.html')

@block4.route('/Exercises/block_4/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_4/exercise_1.html', resultado=data)

@block4.route('/Exercises/block_4/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_4/exercise_2.html', resultado=data)

@block4.route('/Exercises/block_4/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_4/exercise_3.html', resultado=data)

@block4.route('/Games/game_4')
def ruta_game_4():
    return render_template('Games/game_4.html')

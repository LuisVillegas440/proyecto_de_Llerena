# Block 5 - Conditionals
from flask import Blueprint, render_template

# --- Funciones de ejercicios ---
def exercise_1(number=15):
    # number viene del formulario HTML (por ahora valor por defecto)
    if number % 2 == 0:
        return {"number": number, "result": f"{number} is even"}
    else:
        return {"number": number, "result": f"{number} is odd"}

def exercise_2(grade=85.0):
    if grade >= 90:
        letter = "A"
    elif grade >= 80:
        letter = "B"
    elif grade >= 70:
        letter = "C"
    else:
        letter = "D"
    return {"grade": grade, "letter": letter}

def exercise_3(username="admin", password="123"):
    if username == "admin" and password == "123":
        return {"result": "Welcome", "access": True}
    else:
        return {"result": "Access denied", "access": False}


# --- Rutas Flask ---
block5 = Blueprint('block5', __name__)

@block5.route('/blocks/block_5')
def ruta_block5():
    return render_template('blocks/block_5.html')

@block5.route('/Exercises/block_5/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_5/exercise_1.html', resultado=data)

@block5.route('/Exercises/block_5/exercise_2')
def ruta_ejercicio_2():
    data = exercise_2()
    return render_template('Exercises/block_5/exercise_2.html', resultado=data)

@block5.route('/Exercises/block_5/exercise_3')
def ruta_ejercicio_3():
    data = exercise_3()
    return render_template('Exercises/block_5/exercise_3.html', resultado=data)

@block5.route('/Games/game_5')
def ruta_game_5():
    return render_template('Games/game_5.html')

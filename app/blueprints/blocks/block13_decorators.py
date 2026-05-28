# Block 13 - Decorators
from flask import Blueprint, render_template

# --- Decoradores definidos aquí directamente ---
def start_decorator(func):
    def wrapper(*args, **kwargs):
        log = "Starting..."
        result = func(*args, **kwargs)
        return {"log": log, "result": result}
    return wrapper

def positive_number_decorator(func):
    def wrapper(number):
        if number <= 0:
            return None
        return func(number)
    return wrapper

def log(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return {"log": f"Calling function '{func.__name__}'...", "result": result}
    return wrapper


@start_decorator
def say_hello():
    return "Hello world"

@positive_number_decorator
def square(number):
    return number ** 2

@log
def sum_number(a, b):
    return a + b


# --- Funciones de ejercicios ---
def exercise_1():
    result = say_hello()
    return {
        "description": "Decorator that logs 'Starting...' before executing the function.",
        "result":      result
    }

def exercise_2(number=4):
    result = square(number)
    if result is not None:
        return {"number": number, "square": result}
    return {"number": number, "error": "Number must be positive"}

def exercise_3():
    result = sum_number(2, 3)
    explanation = [
        "The @log decorator wraps sum_number(2, 3).",
        "It logs the function name before executing.",
        "Then returns the original result: 5"
    ]
    return {"result": result, "explanation": explanation}


# --- Rutas Flask ---
block13 = Blueprint('block13', __name__)

@block13.route('/blocks/block_13')
def ruta_block13():
    return render_template('blocks/block_13.html')

@block13.route('/Exercises/block_13/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_13/exercise_1.html', resultado=exercise_1())

@block13.route('/Exercises/block_13/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_13/exercise_2.html', resultado=exercise_2())

@block13.route('/Exercises/block_13/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_13/exercise_3.html', resultado=exercise_3())

@block13.route('/Games/game_13')
def ruta_game_13():
    return render_template('Games/game_13.html')

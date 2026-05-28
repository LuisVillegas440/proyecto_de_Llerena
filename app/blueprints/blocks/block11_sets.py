# Block 11 - Sets
from flask import Blueprint, render_template

def exercise_1():
    numbers        = [1, 2, 2, 3, 4, 4, 5]
    unique_numbers = list(set(numbers))
    return {"original_list": numbers, "without_duplicates": unique_numbers}

def exercise_2():
    fruits       = {"Apple", "Banana"}
    original_set = list(fruits.copy())
    fruits.add("Orange")
    after_add    = list(fruits.copy())
    fruits.remove("Banana")
    after_remove = list(fruits.copy())
    return {
        "original_set": original_set,
        "after_add":    after_add,
        "after_remove": after_remove
    }

def exercise_3():
    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}
    return {
        "set_a":               list(set_a),
        "set_b":               list(set_b),
        "union":               list(set_a | set_b),
        "intersection":        list(set_a & set_b),
        "difference_a_b":     list(set_a - set_b),
        "symmetric_diff":     list((set_a | set_b) - (set_a & set_b))
    }

block11 = Blueprint('block11', __name__)

@block11.route('/blocks/block_11')
def ruta_block11():
    return render_template('blocks/block_11.html')

@block11.route('/Exercises/block_11/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_11/exercise_1.html', resultado=exercise_1())

@block11.route('/Exercises/block_11/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_11/exercise_2.html', resultado=exercise_2())

@block11.route('/Exercises/block_11/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_11/exercise_3.html', resultado=exercise_3())

@block11.route('/Games/game_11')
def ruta_game_11():
    return render_template('Games/game_11.html')

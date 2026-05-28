# Block 16 - Files and JSON
from flask import Blueprint, render_template
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data')

def exercise_1():
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, "python.txt")
    with open(path, "w") as f:
        f.write("Python\n")
    with open(path, "r") as f:
        content = f.read()
    return {"content": content.strip()}

def exercise_2():
    os.makedirs(DATA_DIR, exist_ok=True)
    data = {"x": 10, "y": 20}
    path = os.path.join(DATA_DIR, "data_1.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=4)
    with open(path, "r") as f:
        loaded = json.load(f)
    return loaded

def exercise_3():
    os.makedirs(DATA_DIR, exist_ok=True)
    users = [{"name": "Anita", "age": 21}, {"name": "Luke", "age": 32}]
    path  = os.path.join(DATA_DIR, "users_1.json")
    with open(path, "w") as f:
        json.dump(users, f, indent=4)
    with open(path, "r") as f:
        data = json.load(f)
    names = [user["name"] for user in data]
    return {"users": data, "names": names}

block16 = Blueprint('block16', __name__)

@block16.route('/blocks/block_16')
def ruta_block16():
    return render_template('blocks/block_16.html')

@block16.route('/Exercises/block_16/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_16/exercise_1.html', resultado=exercise_1())

@block16.route('/Exercises/block_16/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_16/exercise_2.html', resultado=exercise_2())

@block16.route('/Exercises/block_16/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_16/exercise_3.html', resultado=exercise_3())

@block16.route('/Games/game_16')
def ruta_game_16():
    return render_template('Games/game_16.html')

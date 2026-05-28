# Block 17 - Mixins
from flask import Blueprint, render_template
import json

# --- Mixins definidos aquí directamente ---
class NameValidationMixin:
    @staticmethod
    def validate_name(name):
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        return name.strip()

class PromedioMixin:
    def calcular_promedio(self, grades):
        if not grades:
            return 0
        return round(sum(grades) / len(grades), 2)

class ExportMixin:
    def export_json(self, data):
        return json.dumps(data, indent=2)
    def export_csv(self, data):
        if not data:
            return ""
        headers = ",".join(data[0].keys())
        rows    = [",".join(str(v) for v in row.values()) for row in data]
        return "\n".join([headers] + rows)


# --- Clases ---
class Student(PromedioMixin, NameValidationMixin):
    def __init__(self, name, grades):
        self.name   = name
        self.grades = grades

    def show_average(self):
        return {
            "student": self.name,
            "grades":  self.grades,
            "average": self.calcular_promedio(self.grades)
        }

class Report(ExportMixin):
    def __init__(self, data):
        self.data = data

    def show_json(self):
        return self.export_json(self.data)

    def show_csv(self):
        return self.export_csv(self.data)

class A:
    def method(self): return "Class A"

class B:
    def method(self): return "Class B"

class C(A, B):
    pass


# --- Funciones de ejercicios ---
def exercise_1():
    student = Student("Marlon", [8.5, 9.0, 7.5, 10.0])
    return student.show_average()

def exercise_2():
    users = [
        {"Name": "Marlon", "Email": "marlon@mail.com", "Age": 20},
        {"Name": "Nicole", "Email": "nicole@mail.com", "Age": 22}
    ]
    return users

def exercise_3():
    mro_result = C().method()
    explanation = [
        "class C(A, B) — inherits from A first, then B.",
        "Python's MRO searches left to right: C → A → B.",
        f"C().method() returns: '{mro_result}' (found in A first)"
    ]
    products = [
        {"name": "Laptop", "price": 900, "stock": 5},
        {"name": "Mouse",  "price": 25,  "stock": 20}
    ]
    report = Report(products)
    return {
        "mro_result":  mro_result,
        "explanation": explanation,
        "json_report": report.show_json(),
        "csv_report":  report.show_csv()
    }


# --- Rutas Flask ---
block17 = Blueprint('block17', __name__)

@block17.route('/blocks/block_17')
def ruta_block17():
    return render_template('blocks/block_17.html')

@block17.route('/Exercises/block_17/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_17/exercise_1.html', resultado=exercise_1())

@block17.route('/Exercises/block_17/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_17/exercise_2.html', usuarios=exercise_2())

@block17.route('/Exercises/block_17/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_17/exercise_3.html', resultado=exercise_3())

@block17.route('/Games/game_17')
def ruta_game_17():
    return render_template('Games/game_17.html')

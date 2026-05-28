# Block 18 - Principios de POO y Conceptos Avanzados
from flask import Blueprint, render_template
from abc import ABC, abstractmethod

# ── 1. ABSTRACCIÓN ──────────────────────────────────────────────
class Calculadora:
    def sumar(self, a, b):   return a + b
    def restar(self, a, b):  return a - b
    def multiplicar(self, a, b): return a * b
    def dividir(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

# ── 2. ENCAPSULAMIENTO ──────────────────────────────────────────
class Cuenta:
    def __init__(self):
        self.__saldo = 0        # atributo privado

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Deposit must be positive")
        self.__saldo += valor

    def retirar(self, valor):
        if valor > self.__saldo:
            raise ValueError("Insufficient funds")
        self.__saldo -= valor

    def ver_saldo(self):
        return self.__saldo

# ── 3. HERENCIA ─────────────────────────────────────────────────
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return f"Hi, I'm {self.nombre}"

class Cliente(Persona):
    def __init__(self, nombre, correo):
        super().__init__(nombre)
        self.correo = correo

    def presentarse(self):
        return f"Hi, I'm {self.nombre} — client email: {self.correo}"

class Empleado(Persona):
    def __init__(self, nombre, salario):
        super().__init__(nombre)
        self.salario = salario

    def presentarse(self):
        return f"Hi, I'm {self.nombre} — employee salary: ${self.salario}"

# ── 4. POLIMORFISMO ─────────────────────────────────────────────
class Animal:
    def sound(self): return ""

class Dog(Animal):
    def sound(self): return "Woof!"

class Cat(Animal):
    def sound(self): return "Meow!"

class Cow(Animal):
    def sound(self): return "Moo!"

# ── 5. PROPERTY (getters y setters) ────────────────────────────
class Producto:
    def __init__(self, nombre):
        self.nombre   = nombre
        self.__precio = 0

    @property
    def precio(self):
        return self.__precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("Price cannot be negative")
        self.__precio = valor

# ── 6. CLASES ABSTRACTAS ────────────────────────────────────────
class Figura(ABC):
    @abstractmethod
    def area(self): pass

    @abstractmethod
    def perimeter(self): pass

    def show(self):
        return {
            "shape":     self.__class__.__name__,
            "area":      round(self.area(), 2),
            "perimeter": round(self.perimeter(), 2)
        }

class Rectangle(Figura):
    def __init__(self, width, height):
        self.width  = width
        self.height = height

    def area(self):      return self.width * self.height
    def perimeter(self): return 2 * (self.width + self.height)

class Circle(Figura):
    def __init__(self, radius):
        self.radius = radius

    def area(self):      return 3.14159 * self.radius ** 2
    def perimeter(self): return 2 * 3.14159 * self.radius

class Triangle(Figura):
    def __init__(self, base, height, a, b, c):
        self.base   = base
        self.height = height
        self.a, self.b, self.c = a, b, c

    def area(self):      return 0.5 * self.base * self.height
    def perimeter(self): return self.a + self.b + self.c


# ── FUNCIONES DE EJERCICIOS ─────────────────────────────────────

def exercise_1():
    # Abstracción — el usuario usa la calculadora sin saber cómo suma internamente
    calc = Calculadora()
    return {
        "concept":     "Abstraction — hide complexity, expose only what's needed",
        "sum":         calc.sumar(5, 3),
        "subtraction": calc.restar(10, 4),
        "multiply":    calc.multiplicar(6, 7),
        "divide":      calc.dividir(20, 4)
    }

def exercise_2():
    # Encapsulamiento — __saldo privado, acceso solo por métodos
    cuenta = Cuenta()
    cuenta.depositar(100)
    cuenta.depositar(50)
    cuenta.retirar(30)
    explanation = [
        "__saldo is private (double underscore) — cannot be accessed directly.",
        "cuenta.__saldo → AttributeError",
        "Must use ver_saldo() to read, depositar() and retirar() to modify.",
        "This protects data integrity — no negative deposits, no overdrafts."
    ]
    return {
        "concept":     "Encapsulation — protect data, control access",
        "saldo":       cuenta.ver_saldo(),
        "explanation": explanation
    }

def exercise_3():
    # Herencia — Cliente y Empleado heredan de Persona
    persona  = Persona("Rosa")
    cliente  = Cliente("Marlon", "marlon@mail.com")
    empleado = Empleado("Damara", 1200)

    return {
        "concept": "Inheritance — reuse code from parent class",
        "personas": [
            {"class": "Persona",  "presentation": persona.presentarse()},
            {"class": "Cliente",  "presentation": cliente.presentarse(),  "extra": f"Email: {cliente.correo}"},
            {"class": "Empleado", "presentation": empleado.presentarse(), "extra": f"Salary: ${empleado.salario}"}
        ]
    }

def exercise_4():
    # Polimorfismo — mismo método, diferente comportamiento
    animals = [Dog(), Cat(), Cow()]
    result  = []
    for animal in animals:
        result.append({
            "animal": animal.__class__.__name__,
            "sound":  animal.sound()
        })
    return {
        "concept": "Polymorphism — same method name, different behavior per class",
        "animals": result
    }

def exercise_5():
    # Property — getter y setter con validación
    producto = Producto("Laptop")
    producto.precio = 900

    try:
        bad = Producto("Mouse")
        bad.precio = -10
    except ValueError as e:
        error_msg = str(e)

    explanation = [
        "@property allows reading precio like an attribute: producto.precio",
        "@precio.setter validates before assigning — rejects negative values.",
        "Combines encapsulation with clean attribute-style access."
    ]
    return {
        "concept":        "Property — controlled attribute access with @property",
        "product":        producto.nombre,
        "price":          producto.precio,
        "invalid_price":  -10,
        "error":          error_msg,
        "explanation":    explanation
    }

def exercise_6():
    # Clases abstractas — obligan a implementar métodos
    shapes = [Rectangle(5, 3), Circle(4), Triangle(6, 4, 5, 6, 7)]
    result = [s.show() for s in shapes]
    explanation = [
        "Figura is abstract — cannot be instantiated directly.",
        "Rectangle, Circle, Triangle MUST implement area() and perimeter().",
        "Abstract classes define a contract all subclasses must follow."
    ]
    return {
        "concept":     "Abstract Classes — enforce method implementation",
        "shapes":      result,
        "explanation": explanation
    }


# ── RUTAS FLASK ─────────────────────────────────────────────────
block18 = Blueprint('block18', __name__)

@block18.route('/blocks/block_18')
def ruta_block18():
    return render_template('blocks/block_18.html')

@block18.route('/Exercises/block_18/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_18/exercise_1.html', resultado=exercise_1())

@block18.route('/Exercises/block_18/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_18/exercise_2.html', resultado=exercise_2())

@block18.route('/Exercises/block_18/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_18/exercise_3.html', resultado=exercise_3())

@block18.route('/Exercises/block_18/exercise_4')
def ruta_ejercicio_4():
    return render_template('Exercises/block_18/exercise_4.html', resultado=exercise_4())

@block18.route('/Exercises/block_18/exercise_5')
def ruta_ejercicio_5():
    return render_template('Exercises/block_18/exercise_5.html', resultado=exercise_5())

@block18.route('/Exercises/block_18/exercise_6')
def ruta_ejercicio_6():
    return render_template('Exercises/block_18/exercise_6.html', resultado=exercise_6())

@block18.route('/Games/game_18')
def ruta_game_18():
    return render_template('Games/game_18.html')

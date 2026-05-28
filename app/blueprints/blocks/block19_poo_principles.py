# Block 19 - Principios de POO y Conceptos Avanzados
from flask import Blueprint, render_template
from abc import ABC, abstractmethod

# ── 1. ABSTRACCIÓN ──────────────────────────────────────────────
class Calculadora:
    def sumar(self, a, b):       return a + b
    def restar(self, a, b):      return a - b
    def multiplicar(self, a, b): return a * b
    def dividir(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

# ── 2. ENCAPSULAMIENTO ──────────────────────────────────────────
class Cuenta:
    def __init__(self):
        self.__saldo = 0

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Deposit must be positive")
        self.__saldo += valor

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
        return f"Hi, I'm {self.nombre} — email: {self.correo}"

# ── 4. POLIMORFISMO ─────────────────────────────────────────────
class Animal:
    def sonido(self): return ""

class Perro(Animal):
    def sonido(self): return "Woof! 🐶"

class Gato(Animal):
    def sonido(self): return "Meow! 🐱"

class Vaca(Animal):
    def sonido(self): return "Moo! 🐄"

# ── 5. PROPERTY ─────────────────────────────────────────────────
class PersonaProperty:
    def __init__(self):
        self.__edad = 0

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        if valor < 0:
            raise ValueError("Edad inválida")
        self.__edad = valor

# ── 6. CLASES ABSTRACTAS ────────────────────────────────────────
class ICrud(ABC):
    @abstractmethod
    def crear(self): pass
    @abstractmethod
    def listar(self): pass
    @abstractmethod
    def actualizar(self): pass
    @abstractmethod
    def eliminar(self): pass

class ClienteService(ICrud):
    def __init__(self):
        self.clientes = []

    def crear(self):    return "Cliente creado ✅"
    def listar(self):   return "Listando clientes 📋"
    def actualizar(self): return "Cliente actualizado 🔄"
    def eliminar(self): return "Cliente eliminado 🗑️"

# ── EJERCICIO 1 — Clase abstracta Figura con Triangulo ──────────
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

class Triangulo(Figura):
    def __init__(self, base, height, a, b, c):
        self.base   = base
        self.height = height
        self.a = a
        self.b = b
        self.c = c

    def area(self):      return 0.5 * self.base * self.height
    def perimeter(self): return self.a + self.b + self.c

class Rectangulo(Figura):
    def __init__(self, width, height):
        self.width  = width
        self.height = height

    def area(self):      return self.width * self.height
    def perimeter(self): return 2 * (self.width + self.height)

# ── EJERCICIO 2 — @property en Producto ─────────────────────────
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


# ── FUNCIONES DE EJERCICIOS ──────────────────────────────────────

def exercise_1():
    # Clase abstracta Figura — Triangulo implementa area()
    triangulo  = Triangulo(base=6, height=4, a=5, b=6, c=7)
    rectangulo = Rectangulo(width=5, height=3)

    explanation = [
        "Figura is abstract — cannot be instantiated directly.",
        "Triangulo and Rectangulo MUST implement area() and perimeter().",
        "This enforces a contract: all shapes share the same interface."
    ]
    return {
        "concept":     "Abstract class — obligates subclasses to implement methods",
        "shapes":      [triangulo.show(), rectangulo.show()],
        "explanation": explanation
    }

def exercise_2():
    # @property con setter — validación de precio
    producto = Producto("Laptop")
    producto.precio = 900

    try:
        bad = Producto("Mouse")
        bad.precio = -10
        error_msg = None
    except ValueError as e:
        error_msg = str(e)

    explanation = [
        "@property allows reading precio like an attribute: producto.precio",
        "@precio.setter validates the value before assigning it.",
        "Negative prices raise ValueError — data is protected."
    ]
    return {
        "concept":       "Property — controlled attribute access with @property and @setter",
        "product":       producto.nombre,
        "valid_price":   producto.precio,
        "invalid_price": -10,
        "error":         error_msg,
        "explanation":   explanation
    }

def exercise_3():
    # Jerarquía Animal → Perro, Gato, Vaca
    animals = [Perro(), Gato(), Vaca()]
    result  = []
    for animal in animals:
        result.append({
            "class": animal.__class__.__name__,
            "sound": animal.sonido()
        })

    explanation = [
        "All three inherit from Animal — same method name: sonido()",
        "Each class overrides sonido() with its own behavior.",
        "This is polymorphism: one interface, multiple implementations."
    ]
    return {
        "concept":     "Polymorphism — same method, different behavior per class",
        "animals":     result,
        "explanation": explanation
    }


# ── RUTAS FLASK ──────────────────────────────────────────────────
block19 = Blueprint('block19', __name__)

@block19.route('/blocks/block_19')
def ruta_block19():
    return render_template('blocks/block_19.html')

@block19.route('/Exercises/block_19/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_19/exercise_1.html', resultado=exercise_1())

@block19.route('/Exercises/block_19/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_19/exercise_2.html', resultado=exercise_2())

@block19.route('/Exercises/block_19/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_19/exercise_3.html', resultado=exercise_3())

@block19.route('/Games/game_19')
def ruta_game_19():
    return render_template('Games/game_19.html')

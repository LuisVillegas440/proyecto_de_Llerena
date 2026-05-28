from abc import ABC, abstractmethod

# ── ABSTRACCIÓN ──────────────────────────────────────────────────
class Calculadora:
    def sumar(self, a, b):         return a + b
    def restar(self, a, b):        return a - b
    def multiplicar(self, a, b):   return a * b
    def dividir(self, a, b):
        if b == 0: raise ValueError("Cannot divide by zero")
        return a / b

# ── ENCAPSULAMIENTO ──────────────────────────────────────────────
class Cuenta:
    def __init__(self):
        self.__saldo = 0          # ← doble guion = privado

    def depositar(self, valor):
        if valor <= 0: raise ValueError("Deposit must be positive")
        self.__saldo += valor

    def retirar(self, valor):     # (solo en block 18)
        if valor > self.__saldo: raise ValueError("Insufficient funds")
        self.__saldo -= valor

    def ver_saldo(self):
        return self.__saldo

# ── HERENCIA ────────────────────────────────────────────────────
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return f"Hi, I'm {self.nombre}"

class Cliente(Persona):
    def __init__(self, nombre, correo):
        super().__init__(nombre)  # ← llama al padre
        self.correo = correo

    def presentarse(self):
        return f"Hi, I'm {self.nombre} — email: {self.correo}"

# ── POLIMORFISMO ─────────────────────────────────────────────────
class Animal:
    def sonido(self): return ""   # método base

class Perro(Animal):
    def sonido(self): return "Woof!"  # override

class Gato(Animal):
    def sonido(self): return "Meow!"

# ── PROPERTY ────────────────────────────────────────────────────
class Producto:
    def __init__(self, nombre):
        self.nombre = nombre
        self.__precio = 0         # privado

    @property
    def precio(self):             # getter
        return self.__precio

    @precio.setter
    def precio(self, valor):      # setter con validación
        if valor < 0: raise ValueError("Price cannot be negative")
        self.__precio = valor

# ── CLASE ABSTRACTA ──────────────────────────────────────────────
class Figura(ABC):
    @abstractmethod
    def area(self): pass          # obliga a implementar

    @abstractmethod
    def perimeter(self): pass

    def show(self):               # método concreto compartido
        return {
            "shape":     self.__class__.__name__,
            "area":      round(self.area(), 2),
            "perimeter": round(self.perimeter(), 2)
        }

class Rectangulo(Figura):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):      return self.width * self.height
    def perimeter(self): return 2 * (self.width + self.height)

class Triangulo(Figura):
    def __init__(self, base, height, a, b, c):
        self.base = base; self.height = height
        self.a = a; self.b = b; self.c = c

    def area(self):      return 0.5 * self.base * self.height
    def perimeter(self): return self.a + self.b + self.c
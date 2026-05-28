# Block 20 - Relaciones UML en Código
from flask import Blueprint, render_template
from abc import ABC, abstractmethod

# ── INTERFACES ───────────────────────────────────────────────────
class ICrud(ABC):
    @abstractmethod
    def crear(self): pass
    @abstractmethod
    def listar(self): pass
    @abstractmethod
    def actualizar(self): pass
    @abstractmethod
    def eliminar(self): pass

# ── HERENCIA ─────────────────────────────────────────────────────
class Empresa:
    def __init__(self, nombre):
        self.razonsocial = nombre

class Persona:
    def __init__(self, id, nombre):
        self.id     = id
        self.nombre = nombre

class Cliente(Persona):             # HERENCIA: Cliente ES una Persona
    def __init__(self, id, nombre, correo):
        super().__init__(id, nombre)
        self.correo = correo

class Empleado(Persona):            # HERENCIA: Empleado ES una Persona
    def __init__(self, id, nombre, salario):
        super().__init__(id, nombre)
        self.salario = salario

# ── COMPOSICIÓN ──────────────────────────────────────────────────
class Producto:
    def __init__(self, codigo, nombre, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio

class DetalleVenta:                 # COMPOSICIÓN: creado dentro de Venta
    def __init__(self, producto, cantidad):
        self.producto  = producto
        self.cantidad  = cantidad

    def subtotal(self):
        return self.producto.precio * self.cantidad

    def show(self):
        return {
            "product":  self.producto.nombre,
            "price":    self.producto.precio,
            "quantity": self.cantidad,
            "subtotal": self.subtotal()
        }

# ── AGREGACIÓN + INTERFAZ ─────────────────────────────────────────
class Venta(ICrud):                 # INTERFAZ: Venta CUMPLE ICrud
    def __init__(self, cliente):    # AGREGACIÓN: recibe cliente externo
        self.cliente  = cliente
        self.detalles = []

    def agregar(self, producto, cantidad):
        self.detalles.append(DetalleVenta(producto, cantidad))  # COMPOSICIÓN

    def total(self):
        return sum(d.subtotal() for d in self.detalles)

    # Implementación de ICrud
    def crear(self, empresa):       # ASOCIACIÓN: usa Empresa puntualmente
        return {
            "empresa": empresa.razonsocial,
            "cliente": self.cliente.nombre,
            "message": "Venta creada ✅"
        }
    def listar(self):   return [d.show() for d in self.detalles]
    def actualizar(self): return "Venta actualizada 🔄"
    def eliminar(self): return "Venta eliminada 🗑️"


# ── FUNCIONES DE EJERCICIOS ───────────────────────────────────────

def exercise_1():
    # Identificar todas las relaciones UML del ejemplo integrado
    relations = [
        {"relation": "Herencia",    "example": "Cliente(Persona), Empleado(Persona)",    "description": "Cliente IS-A Persona. Reuses __init__ and nombre via super()."},
        {"relation": "Agregación",  "example": "Venta(cliente)",                         "description": "Venta HAS-A Cliente. Client exists independently — passed from outside."},
        {"relation": "Composición", "example": "self.detalles.append(DetalleVenta(...))", "description": "Venta CREATES DetalleVenta internally. Details cannot exist without the sale."},
        {"relation": "Asociación",  "example": "venta.crear(empresa)",                   "description": "Venta USES Empresa temporarily. No ownership — just passes through."},
        {"relation": "Interfaz",    "example": "class Venta(ICrud)",                     "description": "Venta FULFILLS the ICrud contract — must implement all 4 methods."},
    ]
    return {
        "concept":   "UML Relations — how classes connect and depend on each other",
        "relations": relations
    }

def exercise_2():
    # Agregar Empleado(Persona) — relación de Herencia
    empleado = Empleado("E001", "Damara", 1200)
    cliente  = Cliente("C001", "Marlon", "marlon@mail.com")

    explanation = [
        "Empleado IS-A Persona → this is Inheritance.",
        "super().__init__(id, nombre) reuses Persona's constructor.",
        "Empleado adds its own attribute: salario.",
        "Same pattern as Cliente — both extend Persona differently."
    ]
    return {
        "concept":   "Inheritance — Empleado extends Persona",
        "empleado":  {"id": empleado.id, "nombre": empleado.nombre, "salario": empleado.salario},
        "cliente":   {"id": cliente.id,  "nombre": cliente.nombre,  "correo": cliente.correo},
        "explanation": explanation
    }

def exercise_3():
    # Ejemplo integrado completo
    empresa  = Empresa("SuperMaxi")
    cliente  = Cliente("C001", "Daniel", "d@mail.com")
    p1       = Producto("P01", "Laptop", 900)
    p2       = Producto("P02", "Mouse",  25)

    venta = Venta(cliente)          # Agregación
    venta.agregar(p1, 1)            # Composición
    venta.agregar(p2, 2)            # Composición

    return {
        "concept":  "Integrated UML — all relations working together",
        "creation": venta.crear(empresa),       # Asociación
        "cliente":  venta.cliente.nombre,       # Agregación
        "detalles": venta.listar(),             # Composición
        "total":    venta.total()
    }


# ── RUTAS FLASK ───────────────────────────────────────────────────
block20 = Blueprint('block20', __name__)

@block20.route('/blocks/block_20')
def ruta_block20():
    return render_template('blocks/block_20.html')

@block20.route('/Exercises/block_20/exercise_1')
def ruta_ejercicio_1():
    return render_template('Exercises/block_20/exercise_1.html', resultado=exercise_1())

@block20.route('/Exercises/block_20/exercise_2')
def ruta_ejercicio_2():
    return render_template('Exercises/block_20/exercise_2.html', resultado=exercise_2())

@block20.route('/Exercises/block_20/exercise_3')
def ruta_ejercicio_3():
    return render_template('Exercises/block_20/exercise_3.html', resultado=exercise_3())

@block20.route('/Games/game_20')
def ruta_game_20():
    return render_template('Games/game_20.html')

# Block 21 - Componente Práctico
from flask import Blueprint, render_template


# ─── Clases ──────────────────────────────────────────────────

from abc import ABC, abstractmethod
from flask import Blueprint, render_template


class IGestion(ABC):

    @abstractmethod
    def registrar(self):
        pass


class Hotel:

    def __init__(self, nombre):
        self.nombre = nombre


class Persona:

    def __init__(self, cedula, nombre):
        self.cedula = cedula
        self.nombre = nombre


class Huesped(Persona):

    def __init__(self, cedula, nombre, telefono):
        super().__init__(cedula, nombre)
        self.telefono = telefono


class Administrador(Persona):

    def __init__(self, cedula, nombre, cargo):
        super().__init__(cedula, nombre)
        self.cargo = cargo


class Habitacion:

    def __init__(self, numero, precio):
        self.numero = numero
        self.precio = precio


class DetalleReserva:

    def __init__(self, habitacion, dias):
        self.habitacion = habitacion
        self.dias = dias

    def subtotal(self):
        return self.habitacion.precio * self.dias


class Reserva(IGestion):

    def __init__(self, huesped):
        self.huesped = huesped
        self.detalles = []

    def agregar_habitacion(self, habitacion, dias):
        self.detalles.append(DetalleReserva(habitacion, dias))

    def registrar(self, hotel):
        return f"Hotel: {hotel.nombre}"

    def total(self):
        return sum(d.subtotal() for d in self.detalles)


class DetalleFactura:

    def __init__(self, descripcion, valor):
        self.descripcion = descripcion
        self.valor = valor


class FacturaHospedaje:

    def __init__(self):
        self.detalles = []

    def agregar_detalle(self, descripcion, valor):
        self.detalles.append(DetalleFactura(descripcion, valor))

    def total(self):
        return sum(d.valor for d in self.detalles)


def exercise_1():

    admin = Administrador("0912345678", "Pedro", "Supervisor")

    factura = FacturaHospedaje()

    factura.agregar_detalle("Habitacion 101", 100)
    factura.agregar_detalle("Habitacion 202", 80)

    return [
        {
            "ejercicio": "Ejercicio 1",
            "relacion_1": "Herencia: Huesped a Persona",
            "relacion_2": "Herencia: Administrador a Persona",
            "relacion_3": "Interfaz: Reserva a IGestion",
            "relacion_4": "Agregacion: Reserva a Huesped",
            "relacion_5": "Composicion: Reserva a DetalleReserva",
            "relacion_6": "Asociacion: Reserva a Hotel"
        },
        {
            "ejercicio": "Ejercicio 2",
            "administrador": admin.nombre,
            "cargo": admin.cargo,
            "uml": "Herencia"
        },
        {
            "ejercicio": "Ejercicio 3",
            "total_factura": factura.total()
        }
    ]






    

# ─── Blueprint Flask ─────────────────────────────────────────
block21 = Blueprint('block21', __name__)

@block21.route('/blocks/block_21')
def ruta_block21():
    return render_template('blocks/block_21.html')

@block21.route('/Exercises/block_21/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_21/exercise_1.html', resultado=data)
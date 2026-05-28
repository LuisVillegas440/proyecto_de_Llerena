# 🐍 AprendePOO

Material educativo interactivo para aprender **Programación Orientada a Objetos en Python**, desarrollado como componente universitario con Flask.

---

## ¿Qué es esto?

AprendePOO es una aplicación web construida con Flask que organiza el aprendizaje de Python y POO en **21 bloques temáticos progresivos**. Cada bloque incluye teoría, ejemplos de código con syntax highlighting y ejercicios prácticos con resultados dinámicos.

No importa si nunca has programado antes — el contenido va desde variables y tipos de datos hasta herencia, polimorfismo y relaciones UML.

---

## Stack tecnológico

- **Python 3** — lógica de todos los ejercicios
- **Flask** — framework web, rutas y blueprints
- **Jinja2** — templates HTML dinámicos
- **HTML5 + CSS3** — interfaz con sidebar colapsable y diseño responsivo

---

## Estructura del proyecto

```
Componente de POO/
├── run.py                          # Punto de entrada
├── app/
│   ├── __init__.py                 # create_app() — registra todos los blueprints
│   ├── routes.py                   # Rutas principales: / y /acerca
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── img/
│   │       └── Jirafa de python.png
│   ├── templates/
│   │   ├── base.html               # Layout base con sidebar
│   │   ├── index.html              # Página principal
│   │   ├── acerca.html             # Página acerca del proyecto
│   │   ├── blocks/
│   │   │   ├── block_0.html
│   │   │   ├── block_1.html
│   │   │   └── ... (block_0 a block_20)
│   │   └── Exercises/
│   │       ├── block_0/
│   │       │   ├── exercise_1.html
│   │       │   ├── exercise_2.html
│   │       │   └── exercise_3.html
│   │       └── ... (block_0 a block_20)
│   ├── blueprints/
│   │   └── blocks/
│   │       ├── block0_intro_poo.py
│   │       ├── block1_constructor.py
│   │       └── ... (block0 a block20)
│   └── data/                       # Archivos generados por block16
│       ├── data_1.json
│       └── users_1.json
```

---

## Instalación y ejecución

### 1. Clonar o descomprimir el proyecto

```bash
cd "Componente de POO"
```

### 2. Crear entorno virtual

```bash
python -m venv env
```

### 3. Activar el entorno virtual

**Windows:**
```bash
env\Scripts\activate
```

**macOS / Linux:**
```bash
source env/bin/activate
```

### 4. Instalar dependencias

```bash
pip install flask
```

### 5. Ejecutar la aplicación

```bash
python run.py
```

### 6. Abrir en el navegador

```
http://127.0.0.1:5000
```

---

## Contenido del curso

| # | Bloque | Ejercicios |
|---|--------|-----------|
| 00 | Introducción a la POO | 3 |
| 01 | El Constructor `__init__` | 4 |
| 02 | Variables y Tipos de Datos | 3 |
| 03 | Operadores | 3 |
| 04 | Entrada y Salida | 3 |
| 05 | Condicionales | 3 |
| 06 | Bucles | 3 |
| 07 | Funciones | 3 |
| 08 | Listas | 3 |
| 09 | Tuplas | 3 |
| 10 | Diccionarios | 3 |
| 11 | Conjuntos (set) | 3 |
| 12 | Excepciones | 3 |
| 13 | Decoradores | 3 |
| 14 | Unpacking | 3 |
| 15 | Funciones de Orden Superior | 3 |
| 16 | Archivos y JSON | 3 |
| 17 | Mixins | 3 |
| 18 | Ejercicios Extra | 3 |
| 19 | Principios de POO | 3 |
| 20 | Relaciones UML | 3 |

**Total: 21 bloques · 64 ejercicios**

---

## Cómo está organizado cada bloque

Cada archivo `blockX_nombre.py` sigue la misma estructura:

```python
# 1. Clases del bloque
class MiClase:
    ...

# 2. Funciones de ejercicios — retornan datos, no imprimen
def exercise_1():
    return { ... }

# 3. Blueprint de Flask con sus rutas
blockX = Blueprint('blockX', __name__)

@blockX.route('/blocks/block_X')
def ruta_blockX():
    return render_template('blocks/block_X.html')

@blockX.route('/Exercises/block_X/exercise_1')
def ruta_ejercicio_1():
    data = exercise_1()
    return render_template('Exercises/block_X/exercise_1.html', resultado=data)
```

---

## Rutas principales

| Ruta | Descripción |
|------|-------------|
| `/` | Página principal |
| `/acerca` | Información del proyecto y equipo |
| `/blocks/block_0` | Bloque 00 — Introducción a la POO |
| `/Exercises/block_0/exercise_1` | Ejercicio 1 del bloque 0 |
| `/blocks/block_X` | Cualquier bloque (0–20) |
| `/Exercises/block_X/exercise_Y` | Ejercicio Y del bloque X |

---

## Equipo de desarrollo

Proyecto desarrollado como componente universitario.  
Todos los integrantes participaron como **Desarrolladores Full Stack**.

---

## Notas técnicas

- `input()` no se usa en ningún bloque — Flask no soporta entrada interactiva. Los datos de los ejercicios que originalmente usaban `input()` se simulan con valores por defecto.
- El bloque 16 (Archivos y JSON) escribe archivos en `app/data/` — esta carpeta se crea automáticamente si no existe.
- Los blueprints se registran todos en `app/__init__.py` dentro de `create_app()`.
- La sidebar detecta automáticamente la página activa según la URL y abre el bloque correspondiente.
from flask import Flask
from app.routes import main

# Bloques
from app.blueprints.blocks.block0_intro_poo import block0
from app.blueprints.blocks.block1_constructor import block1
from app.blueprints.blocks.block2_data_types import block2
from app.blueprints.blocks.block3_operators import block3
from app.blueprints.blocks.block4_input_output import block4
from app.blueprints.blocks.block5_conditionals import block5
from app.blueprints.blocks.block6_loops import block6
from app.blueprints.blocks.block7_functions import block7
from app.blueprints.blocks.block8_lists import block8
from app.blueprints.blocks.block9_tuples import block9
from app.blueprints.blocks.block10_dictionaries import block10
from app.blueprints.blocks.block11_sets import block11
from app.blueprints.blocks.block12_exceptions import block12
from app.blueprints.blocks.block13_decorators import block13
from app.blueprints.blocks.block14_unpacking import block14
from app.blueprints.blocks.block15_higher_order_functions import block15
from app.blueprints.blocks.block16_files_json import block16
from app.blueprints.blocks.block17_mixins import block17
from app.blueprints.blocks.block18_exercise_extra import block18
from app.blueprints.blocks.block19_poo_principles import block19
from app.blueprints.blocks.block20_uml import block20
from app.blueprints.blocks.block21_nuevo import block21

def create_app():
    app = Flask(__name__)

    # Rutas principales
    app.register_blueprint(main)

    # Bloques
    app.register_blueprint(block0)
    app.register_blueprint(block1)
    app.register_blueprint(block2)
    app.register_blueprint(block3)
    app.register_blueprint(block4)
    app.register_blueprint(block5)
    app.register_blueprint(block6)
    app.register_blueprint(block7)
    app.register_blueprint(block8)
    app.register_blueprint(block9)
    app.register_blueprint(block10)
    app.register_blueprint(block11)
    app.register_blueprint(block12)
    app.register_blueprint(block13)
    app.register_blueprint(block14)
    app.register_blueprint(block15)
    app.register_blueprint(block16)
    app.register_blueprint(block17)
    app.register_blueprint(block18)
    app.register_blueprint(block19)
    app.register_blueprint(block20)
    app.register_blueprint(block21)

    return app
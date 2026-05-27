from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():

    app = Flask(__name__)

    # BASE DE DATOS SQLITE
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techbol.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # INICIALIZAR EXTENSIONES
    db.init_app(app)
    migrate.init_app(app, db)

    # IMPORTAR BLUEPRINTS
    from app.clientes.routes import bp_clientes
    from app.productos.routes import bp_productos
    from app.pedidos.routes import bp_pedidos

    # REGISTRAR BLUEPRINTS
    app.register_blueprint(bp_clientes, url_prefix='/clientes')
    app.register_blueprint(bp_productos, url_prefix='/productos')
    app.register_blueprint(bp_pedidos, url_prefix='/pedidos')

    # RUTA PRINCIPAL
    @app.route('/')
    def inicio():
        return "Sistema TechBol funcionando"

    return app
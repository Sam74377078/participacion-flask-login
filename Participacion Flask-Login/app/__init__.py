from flask import Flask, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

from config import Config

db = SQLAlchemy()
migrate = Migrate()

login_manager = LoginManager()
bcrypt = Bcrypt()


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    login_manager.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = 'bp_auth.login'

    # MODELOS
    from app.models.medico import Medico
    from app.models.paciente import Paciente
    from app.models.cita import Cita
    from app.models.usuario import Usuario

    # BLUEPRINTS
    from app.bp_medicos.routes import bp_medicos
    from app.bp_pacientes.routes import bp_pacientes
    from app.bp_citas.routes import bp_citas
    from app.bp_auth.routes import bp_auth

    app.register_blueprint(bp_medicos, url_prefix='/medicos')
    app.register_blueprint(bp_pacientes, url_prefix='/pacientes')
    app.register_blueprint(bp_citas, url_prefix='/citas')
    app.register_blueprint(bp_auth)

    @app.route('/')
    def home():
        return redirect('/login')

    return app


@login_manager.user_loader
def load_user(user_id):

    from app.models.usuario import Usuario

    return Usuario.query.get(int(user_id))
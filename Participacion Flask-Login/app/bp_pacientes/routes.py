from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from flask_login import login_required

from app import db
from app.models.paciente import Paciente

bp_pacientes = Blueprint(
    'bp_pacientes',
    __name__
)

# LISTAR
@bp_pacientes.route('/')
@login_required
def listar_pacientes():

    pacientes = Paciente.query.all()

    return render_template(
        'pacientes/index.html',
        pacientes=pacientes
    )

# CREAR
@bp_pacientes.route('/crear', methods=['GET', 'POST'])
@login_required
def crear_paciente():

    if request.method == 'POST':

        nombre = request.form['nombre']
        telefono = request.form['telefono']

        nuevo_paciente = Paciente(
            nombre=nombre,
            telefono=telefono
        )

        db.session.add(nuevo_paciente)
        db.session.commit()

        return redirect('/pacientes/')

    return render_template(
        'pacientes/crear.html'
    )

# EDITAR
@bp_pacientes.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_paciente(id):

    paciente = Paciente.query.get_or_404(id)

    if request.method == 'POST':

        paciente.nombre = request.form['nombre']
        paciente.telefono = request.form['telefono']

        db.session.commit()

        return redirect('/pacientes/')

    return render_template(
        'pacientes/editar.html',
        paciente=paciente
    )

# ELIMINAR
@bp_pacientes.route('/eliminar/<int:id>')
@login_required
def eliminar_paciente(id):

    paciente = Paciente.query.get_or_404(id)

    db.session.delete(paciente)
    db.session.commit()

    return redirect('/pacientes/')
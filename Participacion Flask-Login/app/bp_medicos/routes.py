from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from flask_login import login_required

from app import db
from app.models.medico import Medico

bp_medicos = Blueprint(
    'bp_medicos',
    __name__
)

# LISTAR
@bp_medicos.route('/')
@login_required
def listar_medicos():

    medicos = Medico.query.all()

    return render_template(
        'medicos/index.html',
        medicos=medicos
    )

# CREAR
@bp_medicos.route('/crear', methods=['GET', 'POST'])
@login_required
def crear_medico():

    if request.method == 'POST':

        nombre = request.form['nombre']
        especialidad = request.form['especialidad']

        nuevo_medico = Medico(
            nombre=nombre,
            especialidad=especialidad
        )

        db.session.add(nuevo_medico)
        db.session.commit()

        return redirect('/medicos/')

    return render_template(
        'medicos/crear.html'
    )

# EDITAR
@bp_medicos.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_medico(id):

    medico = Medico.query.get_or_404(id)

    if request.method == 'POST':

        medico.nombre = request.form['nombre']
        medico.especialidad = request.form['especialidad']

        db.session.commit()

        return redirect('/medicos/')

    return render_template(
        'medicos/editar.html',
        medico=medico
    )

# ELIMINAR
@bp_medicos.route('/eliminar/<int:id>')
@login_required
def eliminar_medico(id):

    medico = Medico.query.get_or_404(id)

    db.session.delete(medico)
    db.session.commit()

    return redirect('/medicos/')
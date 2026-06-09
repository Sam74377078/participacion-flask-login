from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from flask_login import login_required

from app import db
from app.models.cita import Cita
from app.models.medico import Medico
from app.models.paciente import Paciente

bp_citas = Blueprint(
    'bp_citas',
    __name__
)

@bp_citas.route('/')
@login_required
def listar_citas():

    citas = Cita.query.all()

    return render_template(
        'citas/index.html',
        citas=citas
    )

@bp_citas.route('/crear', methods=['GET', 'POST'])
@login_required
def crear_cita():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        fecha = request.form['fecha']
        hora = request.form['hora']
        medico_id = request.form['medico_id']
        paciente_id = request.form['paciente_id']

        nueva_cita = Cita(
            fecha=fecha,
            hora=hora,
            medico_id=medico_id,
            paciente_id=paciente_id
        )

        db.session.add(nueva_cita)
        db.session.commit()

        return redirect('/citas/')

    return render_template(
        'citas/crear.html',
        medicos=medicos,
        pacientes=pacientes
    )

@bp_citas.route('/eliminar/<int:id>')
@login_required
def eliminar_cita(id):

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    return redirect('/citas/')
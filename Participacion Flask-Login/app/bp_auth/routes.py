from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from flask_login import login_user
from flask_login import logout_user

from app import db
from app import bcrypt

from app.models.usuario import Usuario

bp_auth = Blueprint(
    'bp_auth',
    __name__
)

@bp_auth.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode('utf-8')

        usuario = Usuario(
            username=username,
            password=password_hash
        )

        db.session.add(usuario)
        db.session.commit()

        return redirect('/login')

    return render_template(
        'auth/register.html'
    )


@bp_auth.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        usuario = Usuario.query.filter_by(
            username=username
        ).first()

        if usuario and bcrypt.check_password_hash(
            usuario.password,
            password
        ):

            login_user(usuario)

            return redirect('/medicos/')

    return render_template(
        'auth/login.html'
    )


@bp_auth.route('/logout')
def logout():

    logout_user()

    return redirect('/login')
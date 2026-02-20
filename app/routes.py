from flask import Blueprint, render_template, request, redirect, url_for
from .models import User, Proyecto
from .database import db
from werkzeug.security import generate_password_hash

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nuevo_usuario = User(
            nombre=request.form['nombre'],
            apellido=request.form['apellido'],
            email=request.form['email'],
            password=generate_password_hash(request.form['password']),
            fecha_nacimiento=request.form['fecha_nacimiento']
        )
        db.session.add(nuevo_usuario)
        db.session.commit()
        return redirect(url_for('main.checkout'))

    return render_template('register.html')
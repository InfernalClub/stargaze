from flask_app import app
from flask import render_template, redirect, request, session, flash
from flask_app.models.usuario import Usuario
import bcrypt

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/registro", methods=["POST"])
def registro():
    data = {
        "nombre": request.form["nombre"],
        "apellido": request.form["apellido"],
        "email": request.form["email"],
        "password": request.form["password"],
        "confirmar": request.form["confirmar"]
    }
    if not Usuario.validar_registro(data):
        return redirect("/")
    hash_password = bcrypt.hashpw(data["password"].encode(), bcrypt.gensalt()).decode()
    usuario_id = Usuario.crear({
        "nombre": data["nombre"],
        "apellido": data["apellido"],
        "email": data["email"],
        "password": hash_password
    })
    session["usuario_id"] = usuario_id
    return redirect("/dashboard")

@app.route("/login", methods=["POST"])
def login():
    data = {
        "email": request.form["email"],
        "password": request.form["password"]
    }
    if not Usuario.validar_login(data):
        return redirect("/")
    usuario = Usuario.buscar_por_email(data["email"])
    if not usuario:
        flash("El email no esta registrado", "login")
        return redirect("/")
    if not bcrypt.checkpw(data["password"].encode(), usuario.password.encode()):
        flash("La contrasena es incorrecta", "login")
        return redirect("/")
    session["usuario_id"] = usuario.id
    return redirect("/dashboard")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
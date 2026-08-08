from flask_app import app
from flask import render_template, redirect, request, session, flash
from flask_app.models.usuario import Usuario
from flask_app.models.publicacion import Publicacion
from flask_app.models.like import Like

@app.route("/dashboard")
def dashboard():
    if "usuario_id" not in session:
        return redirect("/")
    usuario = Usuario.buscar_por_id(session["usuario_id"])
    publicaciones = Publicacion.obtener_todas(session["usuario_id"])
    return render_template("dashboard.html", usuario=usuario, publicaciones=publicaciones)

@app.route("/publicaciones/crear", methods=["POST"])
def crear_publicacion():
    if "usuario_id" not in session:
        return redirect("/")
    data = {
        "nombre": request.form["nombre"],
        "fecha_encuentro": request.form["fecha_encuentro"],
        "lugar_encuentro": request.form["lugar_encuentro"],
        "descripcion": request.form["descripcion"],
        "usuario_id": session["usuario_id"]
    }
    if not Publicacion.validar(data):
        return redirect("/dashboard")
    Publicacion.crear(data)
    return redirect("/dashboard")

@app.route("/editar/<int:id>")
def editar_publicacion(id):
    if "usuario_id" not in session:
        return redirect("/")
    publicacion = Publicacion.buscar_por_id(id)
    if not publicacion or publicacion.usuario_id != session["usuario_id"]:
        return redirect("/dashboard")
    return render_template("editar.html", publicacion=publicacion)

@app.route("/publicaciones/actualizar/<int:id>", methods=["POST"])
def actualizar_publicacion(id):
    if "usuario_id" not in session:
        return redirect("/")
    publicacion = Publicacion.buscar_por_id(id)
    if not publicacion or publicacion.usuario_id != session["usuario_id"]:
        return redirect("/dashboard")
    data = {
        "id": id,
        "nombre": request.form["nombre"],
        "fecha_encuentro": request.form["fecha_encuentro"],
        "lugar_encuentro": request.form["lugar_encuentro"],
        "descripcion": request.form["descripcion"]
    }
    if not Publicacion.validar(data, publicacion_id=id):
        return redirect(f"/editar/{id}")
    Publicacion.actualizar(data)
    return redirect("/dashboard")

@app.route("/publicaciones/eliminar/<int:id>")
def eliminar_publicacion(id):
    if "usuario_id" not in session:
        return redirect("/")
    publicacion = Publicacion.buscar_por_id(id)
    if not publicacion or publicacion.usuario_id != session["usuario_id"]:
        return redirect("/dashboard")
    Publicacion.eliminar(id)
    return redirect("/dashboard")

@app.route("/publicaciones/like/<int:id>")
def dar_like(id):
    if "usuario_id" not in session:
        return redirect("/")
    if not Like.existe(session["usuario_id"], id):
        Like.crear({"usuario_id": session["usuario_id"], "publicacion_id": id})
    return redirect("/dashboard")
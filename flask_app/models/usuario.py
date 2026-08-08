from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')

class Usuario:
    def __init__(self, data):
        self.id = data["id"]
        self.nombre = data["nombre"]
        self.apellido = data["apellido"]
        self.email = data["email"]
        self.password = data["password"]
        self.created_at = data["created_at"]
        self.updated_at = data["updated_at"]

    @classmethod
    def crear(cls, data):
        query = "INSERT INTO usuarios (nombre, apellido, email, password) VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s)"
        return connectToMySQL("stargaze").query_db(query, data)

    @classmethod
    def buscar_por_email(cls, email):
        query = "SELECT * FROM usuarios WHERE email = %(email)s"
        resultado = connectToMySQL("stargaze").query_db(query, {"email": email})
        if resultado:
            return cls(resultado[0])
        return None

    @classmethod
    def buscar_por_id(cls, id):
        query = "SELECT * FROM usuarios WHERE id = %(id)s"
        resultado = connectToMySQL("stargaze").query_db(query, {"id": id})
        if resultado:
            return cls(resultado[0])
        return None

    @staticmethod
    def validar_registro(data):
        es_valido = True
        if len(data["nombre"]) < 2:
            flash("El nombre debe tener al menos 2 caracteres", "registro")
            es_valido = False
        if len(data["apellido"]) < 2:
            flash("El apellido debe tener al menos 2 caracteres", "registro")
            es_valido = False
        if not EMAIL_REGEX.match(data["email"]):
            flash("El email debe tener un formato valido", "registro")
            es_valido = False
        elif Usuario.buscar_por_email(data["email"]):
            flash("El email ya esta registrado", "registro")
            es_valido = False
        if len(data["password"]) < 1:
            flash("La Contraseña es obligatoria", "registro")
            es_valido = False
        if data["password"] != data["confirmar"]:
            flash("La Contraseña y confirmacion deben ser iguales", "registro")
            es_valido = False
        return es_valido

    @staticmethod
    def validar_login(data):
        es_valido = True
        if len(data["email"]) < 1 or len(data["password"]) < 1:
            flash("Todos los campos son obligatorios", "login")
            es_valido = False
        return es_valido
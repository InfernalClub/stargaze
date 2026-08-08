from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash

class Publicacion:
    def __init__(self, data):
        self.id = data["id"]
        self.nombre = data["nombre"]
        self.fecha_encuentro = data["fecha_encuentro"]
        self.lugar_encuentro = data["lugar_encuentro"]
        self.descripcion = data["descripcion"]
        self.usuario_id = data["usuario_id"]
        self.created_at = data["created_at"]
        self.updated_at = data["updated_at"]
        self.usuario_nombre = data.get("usuario_nombre")
        self.total_likes = data.get("total_likes", 0)
        self.usuario_dio_like = data.get("usuario_dio_like", 0)

    @classmethod
    def crear(cls, data):
        query = """
            INSERT INTO publicaciones (nombre, fecha_encuentro, lugar_encuentro, descripcion, usuario_id)
            VALUES (%(nombre)s, %(fecha_encuentro)s, %(lugar_encuentro)s, %(descripcion)s, %(usuario_id)s)
        """
        return connectToMySQL("stargaze").query_db(query, data)

    @classmethod
    def actualizar(cls, data):
        query = """
            UPDATE publicaciones SET nombre = %(nombre)s, fecha_encuentro = %(fecha_encuentro)s,
            lugar_encuentro = %(lugar_encuentro)s, descripcion = %(descripcion)s WHERE id = %(id)s
        """
        return connectToMySQL("stargaze").query_db(query, data)

    @classmethod
    def eliminar(cls, id):
        query = "DELETE FROM publicaciones WHERE id = %(id)s"
        return connectToMySQL("stargaze").query_db(query, {"id": id})

    @classmethod
    def buscar_por_id(cls, id):
        query = "SELECT * FROM publicaciones WHERE id = %(id)s"
        resultado = connectToMySQL("stargaze").query_db(query, {"id": id})
        if resultado:
            return cls(resultado[0])
        return None

    @classmethod
    def buscar_por_nombre(cls, nombre):
        query = "SELECT * FROM publicaciones WHERE nombre = %(nombre)s"
        resultado = connectToMySQL("stargaze").query_db(query, {"nombre": nombre})
        if resultado:
            return cls(resultado[0])
        return None

    @classmethod
    def obtener_todas(cls, usuario_id):
        query = """
            SELECT p.*, u.nombre AS usuario_nombre,
            (SELECT COUNT(*) FROM likes l WHERE l.publicacion_id = p.id) AS total_likes,
            (SELECT COUNT(*) FROM likes l2 WHERE l2.publicacion_id = p.id AND l2.usuario_id = %(usuario_id)s) AS usuario_dio_like
            FROM publicaciones p
            JOIN usuarios u ON p.usuario_id = u.id
            ORDER BY p.fecha_encuentro ASC
        """
        resultado = connectToMySQL("stargaze").query_db(query, {"usuario_id": usuario_id})
        publicaciones = []
        for fila in resultado:
            publicaciones.append(cls(fila))
        return publicaciones

    @staticmethod
    def validar(data, publicacion_id=None):
        es_valido = True
        if len(data["nombre"]) < 1:
            flash("El nombre es obligatorio", "publicacion")
            es_valido = False
        else:
            existente = Publicacion.buscar_por_nombre(data["nombre"])
            if existente and existente.id != publicacion_id:
                flash("El nombre debe ser unico", "publicacion")
                es_valido = False
        if len(data["fecha_encuentro"]) < 1:
            flash("La fecha de encuentro es obligatoria", "publicacion")
            es_valido = False
        if len(data["lugar_encuentro"]) < 1:
            flash("El lugar de encuentro es obligatorio", "publicacion")
            es_valido = False
        if len(data["descripcion"]) < 1:
            flash("La descripcion no puede estar vacia", "publicacion")
            es_valido = False
        return es_valido
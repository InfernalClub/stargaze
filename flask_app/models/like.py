from flask_app.config.mysqlconnection import connectToMySQL

class Like:
    def __init__(self, data):
        self.id = data["id"]
        self.usuario_id = data["usuario_id"]
        self.publicacion_id = data["publicacion_id"]

    @classmethod
    def crear(cls, data):
        query = "INSERT INTO likes (usuario_id, publicacion_id) VALUES (%(usuario_id)s, %(publicacion_id)s)"
        return connectToMySQL("stargaze").query_db(query, data)

    @classmethod
    def existe(cls, usuario_id, publicacion_id):
        query = "SELECT * FROM likes WHERE usuario_id = %(usuario_id)s AND publicacion_id = %(publicacion_id)s"
        resultado = connectToMySQL("stargaze").query_db(query, {"usuario_id": usuario_id, "publicacion_id": publicacion_id})
        return len(resultado) > 0 if resultado else False
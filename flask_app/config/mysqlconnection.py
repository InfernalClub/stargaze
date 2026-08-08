import pymysql.cursors
import os

class MySQLConnection:
    def __init__(self, db):
        connection = pymysql.connect(
            host=os.environ.get("MYSQLHOST", "127.0.0.1"),
            port=int(os.environ.get("MYSQLPORT", 3307)),
            user=os.environ.get("MYSQLUSER", "root"),
            password=os.environ.get("MYSQLPASSWORD", ""),
            db=os.environ.get("MYSQLDATABASE", db),
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )
        self.connection = connection

    def query_db(self, query, data=None):
        with self.connection.cursor() as cursor:
            try:
                cursor.execute(query, data)
                if query.lower().strip().startswith("insert"):
                    self.connection.commit()
                    return cursor.lastrowid
                elif query.lower().strip().startswith(("select", "show")):
                    result = cursor.fetchall()
                    return result
                else:
                    self.connection.commit()
            except Exception as e:
                print("Something went wrong", e)
                return False
            finally:
                self.connection.close()

def connectToMySQL(db):
    return MySQLConnection(db)
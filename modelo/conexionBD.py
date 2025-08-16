import mysql.connector
from mysql.connector import Error

class ConexionBD:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost:3309",        # Servidor MySQL
                user="root",            # Usuario MySQL
                password="",  # Contraseña de MySQL
                database="sistemaVuelos"  # Nombre de la BD
            )

            if self.connection.is_connected():
                print("✅ Conexión exitosa a la base de datos")

        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")

    def obtenerConexion(self):
        return self.connection

    def cerrarConexion(self):
        if self.connection.is_connected():
            self.connection.close()
            print("🔒 Conexión cerrada")

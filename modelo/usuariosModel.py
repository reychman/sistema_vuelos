# modelo/usuariosModel.py
from modelo.conexionBD import ConexionBD

class UsuariosModel:
    def __init__(self):
        self.conexion = ConexionBD().obtenerConexion()

    def listarUsuarios(self):
        cursor = self.conexion.cursor(dictionary=True)
        query = "SELECT * FROM usuarios"
        cursor.execute(query)
        resultados = cursor.fetchall()
        cursor.close()
        return resultados

    def insertarUsuario(self, nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario):
        cursor = self.conexion.cursor()
        query = """
        INSERT INTO usuarios(nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario) 
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        valores = (nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario)
        cursor.execute(query, valores)
        self.conexion.commit()
        cursor.close()
        return True

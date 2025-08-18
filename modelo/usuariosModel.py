from modelo.conexionBD import ConexionBD
from mysql.connector import Error
import hashlib

class UsuariosModel:
    def __init__(self):
        self.db = ConexionBD()

    def listarUsuarios(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM usuarios ORDER BY nombreCompleto"
            cursor.execute(query)
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al listar usuarios: {e}")
            return []

    def buscarUsuarioPorId(self, idUsuario):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM usuarios WHERE idUsuario = %s"
            cursor.execute(query, (idUsuario,))
            resultado = cursor.fetchone()
            cursor.close()
            return resultado
        except Error as e:
            print(f"Error al buscar usuario: {e}")
            return None

    def buscarUsuarioPorDocumento(self, documento):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM usuarios WHERE documentoIdentidad = %s"
            cursor.execute(query, (documento,))
            resultado = cursor.fetchone()
            cursor.close()
            return resultado
        except Error as e:
            print(f"Error al buscar usuario por documento: {e}")
            return None

    def validarLogin(self, correo, contrasena):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM usuarios WHERE correoElectronico = %s AND contrasena = %s"
            cursor.execute(query, (correo, contrasena))
            resultado = cursor.fetchone()
            cursor.close()
            return resultado
        except Error as e:
            print(f"Error en validación de login: {e}")
            return None

    def insertarUsuario(self, nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario='Cliente'):
        try:
            # Verificar que el documento y correo no existan
            if self.buscarUsuarioPorDocumento(documentoIdentidad):
                return False, "El documento de identidad ya está registrado"
            
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = """
            INSERT INTO usuarios(nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario) 
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            valores = (nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario)
            cursor.execute(query, valores)
            conexion.commit()
            cursor.close()
            return True, "Usuario registrado exitosamente"
        except Error as e:
            print(f"Error al insertar usuario: {e}")
            return False, f"Error: {e}"

    def actualizarUsuario(self, idUsuario, nombreCompleto, documentoIdentidad, correoElectronico, telefono, tipoUsuario):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = """
            UPDATE usuarios 
            SET nombreCompleto=%s, documentoIdentidad=%s, correoElectronico=%s, telefono=%s, tipoUsuario=%s 
            WHERE idUsuario=%s
            """
            valores = (nombreCompleto, documentoIdentidad, correoElectronico, telefono, tipoUsuario, idUsuario)
            cursor.execute(query, valores)
            conexion.commit()
            cursor.close()
            return True, "Usuario actualizado exitosamente"
        except Error as e:
            print(f"Error al actualizar usuario: {e}")
            return False, f"Error: {e}"

    def eliminarUsuario(self, idUsuario):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = "DELETE FROM usuarios WHERE idUsuario = %s"
            cursor.execute(query, (idUsuario,))
            conexion.commit()
            cursor.close()
            return True, "Usuario eliminado exitosamente"
        except Error as e:
            print(f"Error al eliminar usuario: {e}")
            return False, f"Error: {e}"

    def contarUsuariosPorTipo(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT tipoUsuario, COUNT(*) as cantidad FROM usuarios GROUP BY tipoUsuario"
            cursor.execute(query)
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al contar usuarios: {e}")
            return []
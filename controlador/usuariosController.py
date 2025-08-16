# controlador/usuariosController.py
from modelo.usuariosModel import UsuariosModel

class UsuariosController:
    def __init__(self):
        self.modelo = UsuariosModel()

    def obtenerUsuarios(self):
        return self.modelo.listarUsuarios()

    def registrarUsuario(self, nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario):
        return self.modelo.insertarUsuario(nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario)

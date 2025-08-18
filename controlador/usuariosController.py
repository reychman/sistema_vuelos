from modelo.usuariosModel import UsuariosModel

class UsuariosController:
    def __init__(self):
        self.modelo = UsuariosModel()

    def obtenerUsuarios(self):
        """Obtiene lista de todos los usuarios"""
        return self.modelo.listarUsuarios()

    def buscarUsuario(self, idUsuario):
        """Busca un usuario por ID"""
        return self.modelo.buscarUsuarioPorId(idUsuario)

    def validarCredenciales(self, correo, contrasena):
        """Valida las credenciales de login"""
        return self.modelo.validarLogin(correo, contrasena)

    def registrarUsuario(self, nombreCompleto, documentoIdentidad, correoElectronico, telefono, contrasena, tipoUsuario='Cliente'):
        """Registra un nuevo usuario"""
        # Validaciones básicas
        if not nombreCompleto or len(nombreCompleto.strip()) < 3:
            return False, "El nombre debe tener al menos 3 caracteres"
        
        if not documentoIdentidad or len(documentoIdentidad.strip()) < 5:
            return False, "El documento debe tener al menos 5 caracteres"
        
        if not correoElectronico or '@' not in correoElectronico:
            return False, "Ingrese un correo electrónico válido"
        
        if not contrasena or len(contrasena) < 4:
            return False, "La contraseña debe tener al menos 4 caracteres"
        
        return self.modelo.insertarUsuario(
            nombreCompleto.strip(),
            documentoIdentidad.strip(),
            correoElectronico.strip().lower(),
            telefono.strip() if telefono else None,
            contrasena,
            tipoUsuario
        )

    def actualizarUsuario(self, idUsuario, nombreCompleto, documentoIdentidad, correoElectronico, telefono, tipoUsuario):
        """Actualiza los datos de un usuario"""
        # Validaciones básicas
        if not nombreCompleto or len(nombreCompleto.strip()) < 3:
            return False, "El nombre debe tener al menos 3 caracteres"
        
        if not documentoIdentidad or len(documentoIdentidad.strip()) < 5:
            return False, "El documento debe tener al menos 5 caracteres"
        
        if not correoElectronico or '@' not in correoElectronico:
            return False, "Ingrese un correo electrónico válido"
        
        return self.modelo.actualizarUsuario(
            idUsuario,
            nombreCompleto.strip(),
            documentoIdentidad.strip(),
            correoElectronico.strip().lower(),
            telefono.strip() if telefono else None,
            tipoUsuario
        )

    def eliminarUsuario(self, idUsuario):
        """Elimina un usuario"""
        return self.modelo.eliminarUsuario(idUsuario)

    def obtenerEstadisticas(self):
        """Obtiene estadísticas de usuarios"""
        return self.modelo.contarUsuariosPorTipo()

    def verificarDocumentoExiste(self, documento):
        """Verifica si ya existe un documento registrado"""
        usuario = self.modelo.buscarUsuarioPorDocumento(documento)
        return usuario is not None
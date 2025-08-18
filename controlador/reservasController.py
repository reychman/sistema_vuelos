from modelo.reservasModel import ReservasModel

class ReservasController:
    def __init__(self):
        self.modelo = ReservasModel()

    def obtenerReservas(self, idUsuario=None):
        """Obtiene lista de reservas, opcionalmente filtradas por usuario"""
        return self.modelo.listarReservas(idUsuario)

    def buscarReserva(self, idReserva):
        """Busca una reserva por ID"""
        return self.modelo.buscarReservaPorId(idReserva)

    def crearReserva(self, idUsuario, idVuelo, clase, cantidadPasajeros):
        """Crea una nueva reserva"""
        # Validaciones básicas
        if not idUsuario or not idVuelo:
            return False, "Debe especificar usuario y vuelo", None
        
        if clase not in ['Economica', 'Ejecutiva']:
            return False, "La clase debe ser 'Economica' o 'Ejecutiva'", None
        
        try:
            cantidad = int(cantidadPasajeros)
            if cantidad <= 0 or cantidad > 9:
                return False, "La cantidad de pasajeros debe estar entre 1 y 9", None
        except ValueError:
            return False, "La cantidad de pasajeros debe ser un número válido", None
        
        return self.modelo.insertarReserva(idUsuario, idVuelo, clase, cantidad)

    def cancelarReserva(self, idReserva):
        """Cancela una reserva"""
        return self.modelo.eliminarReserva(idReserva)

    def obtenerPasajeros(self, idReserva):
        """Obtiene lista de pasajeros de una reserva"""
        return self.modelo.listarPasajerosPorReserva(idReserva)

    def agregarPasajero(self, idReserva, nombreCompleto, documentoIdentidad):
        """Agrega un pasajero a una reserva"""
        # Validaciones básicas
        if not nombreCompleto or len(nombreCompleto.strip()) < 3:
            return False, "El nombre debe tener al menos 3 caracteres"
        
        if not documentoIdentidad or len(documentoIdentidad.strip()) < 5:
            return False, "El documento debe tener al menos 5 caracteres"
        
        return self.modelo.insertarPasajero(
            idReserva,
            nombreCompleto.strip(),
            documentoIdentidad.strip()
        )

    def obtenerEstadisticas(self):
        """Obtiene estadísticas de reservas"""
        return self.modelo.obtenerEstadisticasReservas()

    def calcularCostoReserva(self, idReserva):
        """Calcula el costo total de una reserva"""
        return self.modelo.calcularMontoReserva(idReserva)

    def validarCapacidadPasajeros(self, idReserva, cantidadDeseada):
        """Valida que no se exceda la capacidad de pasajeros"""
        pasajeros_actuales = len(self.modelo.listarPasajerosPorReserva(idReserva))
        reserva = self.modelo.buscarReservaPorId(idReserva)
        
        if reserva:
            capacidad_maxima = reserva['cantidadPasajeros']
            return (pasajeros_actuales + cantidadDeseada) <= capacidad_maxima
        return False

    def obtenerResumenReserva(self, idReserva):
        """Obtiene un resumen completo de la reserva"""
        reserva = self.modelo.buscarReservaPorId(idReserva)
        if not reserva:
            return None
        
        pasajeros = self.modelo.listarPasajerosPorReserva(idReserva)
        monto_total = self.modelo.calcularMontoReserva(idReserva)
        
        return {
            'reserva': reserva,
            'pasajeros': pasajeros,
            'monto_total': monto_total,
            'pasajeros_registrados': len(pasajeros),
            'pasajeros_faltantes': reserva['cantidadPasajeros'] - len(pasajeros)
        }
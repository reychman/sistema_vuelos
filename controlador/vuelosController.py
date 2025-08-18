from modelo.vuelosModel import VuelosModel
from datetime import datetime, date

class VuelosController:
    def __init__(self):
        self.modelo = VuelosModel()

    def obtenerVuelos(self, estado=None):
        """Obtiene lista de vuelos, opcionalmente filtrados por estado"""
        return self.modelo.listarVuelos(estado)

    def buscarVuelo(self, idVuelo):
        """Busca un vuelo por ID"""
        return self.modelo.buscarVueloPorId(idVuelo)

    def buscarVuelosRuta(self, origen, destino, fechaSalida=None):
        """Busca vuelos por ruta y fecha"""
        return self.modelo.buscarVuelosPorRuta(origen, destino, fechaSalida)

    def registrarVuelo(self, numeroVuelo, origen, destino, fechaSalida, horaSalida, duracion, aerolinea, precio):
        """Registra un nuevo vuelo"""
        # Validaciones básicas
        if not numeroVuelo or len(numeroVuelo.strip()) < 3:
            return False, "El número de vuelo debe tener al menos 3 caracteres"
        
        if not origen or not destino:
            return False, "Debe especificar origen y destino"
        
        if origen.strip().lower() == destino.strip().lower():
            return False, "El origen y destino no pueden ser iguales"
        
        try:
            fecha_obj = datetime.strptime(fechaSalida, '%Y-%m-%d').date()
            if fecha_obj < date.today():
                return False, "La fecha de salida no puede ser anterior a hoy"
        except ValueError:
            return False, "Formato de fecha inválido (YYYY-MM-DD)"
        
        try:
            datetime.strptime(horaSalida, '%H:%M:%S')
        except ValueError:
            return False, "Formato de hora inválido (HH:MM:SS)"
        
        try:
            datetime.strptime(duracion, '%H:%M:%S')
        except ValueError:
            return False, "Formato de duración inválido (HH:MM:SS)"
        
        try:
            precio_float = float(precio)
            if precio_float <= 0:
                return False, "El precio debe ser mayor a 0"
        except ValueError:
            return False, "El precio debe ser un número válido"
        
        return self.modelo.insertarVuelo(
            numeroVuelo.strip().upper(),
            origen.strip().title(),
            destino.strip().title(),
            fechaSalida,
            horaSalida,
            duracion,
            aerolinea.strip(),
            precio_float
        )

    def cambiarEstadoVuelo(self, idVuelo, estado):
        """Cambia el estado de un vuelo"""
        estados_validos = ['Programado', 'EnVuelo', 'Cancelado', 'Aterrizado']
        if estado not in estados_validos:
            return False, f"Estado inválido. Debe ser uno de: {', '.join(estados_validos)}"
        
        return self.modelo.actualizarEstadoVuelo(idVuelo, estado)

    def obtenerCiudadesDisponibles(self):
        """Obtiene lista de ciudades disponibles"""
        return self.modelo.obtenerCiudades()

    def obtenerAerolineasDisponibles(self):
        """Obtiene lista de aerolíneas disponibles"""
        return self.modelo.obtenerAerolineas()

    def obtenerEstadisticas(self):
        """Obtiene estadísticas de vuelos"""
        return self.modelo.contarVuelosPorEstado()

    def validarFechaVuelo(self, fecha_str):
        """Valida que la fecha del vuelo sea válida"""
        try:
            fecha_obj = datetime.strptime(fecha_str, '%Y-%m-%d').date()
            return fecha_obj >= date.today()
        except ValueError:
            return False

    def formatearDuracion(self, duracion_str):
        """Convierte duración en formato legible"""
        try:
            tiempo = datetime.strptime(duracion_str, '%H:%M:%S').time()
            horas = tiempo.hour
            minutos = tiempo.minute
            
            if horas > 0 and minutos > 0:
                return f"{horas}h {minutos}m"
            elif horas > 0:
                return f"{horas}h"
            else:
                return f"{minutos}m"
        except:
            return duracion_str
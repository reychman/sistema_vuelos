from modelo.conexionBD import ConexionBD
from mysql.connector import Error

class ReservasModel:
    def __init__(self):
        self.db = ConexionBD()

    def listarReservas(self, idUsuario=None):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            
            if idUsuario:
                query = """
                SELECT r.*, u.nombreCompleto as nombreUsuario, v.numeroVuelo, v.origen, v.destino, 
                       v.fechaSalida, v.horaSalida, v.aerolinea, v.precio
                FROM reservas r
                JOIN usuarios u ON r.idUsuario = u.idUsuario
                JOIN vuelos v ON r.idVuelo = v.idVuelo
                WHERE r.idUsuario = %s
                ORDER BY r.fechaReserva DESC
                """
                cursor.execute(query, (idUsuario,))
            else:
                query = """
                SELECT r.*, u.nombreCompleto as nombreUsuario, v.numeroVuelo, v.origen, v.destino, 
                       v.fechaSalida, v.horaSalida, v.aerolinea, v.precio
                FROM reservas r
                JOIN usuarios u ON r.idUsuario = u.idUsuario
                JOIN vuelos v ON r.idVuelo = v.idVuelo
                ORDER BY r.fechaReserva DESC
                """
                cursor.execute(query)
            
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al listar reservas: {e}")
            return []

    def buscarReservaPorId(self, idReserva):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = """
            SELECT r.*, u.nombreCompleto as nombreUsuario, v.numeroVuelo, v.origen, v.destino, 
                   v.fechaSalida, v.horaSalida, v.aerolinea, v.precio
            FROM reservas r
            JOIN usuarios u ON r.idUsuario = u.idUsuario
            JOIN vuelos v ON r.idVuelo = v.idVuelo
            WHERE r.idReserva = %s
            """
            cursor.execute(query, (idReserva,))
            resultado = cursor.fetchone()
            cursor.close()
            return resultado
        except Error as e:
            print(f"Error al buscar reserva: {e}")
            return None

    def insertarReserva(self, idUsuario, idVuelo, clase, cantidadPasajeros):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = """
            INSERT INTO reservas(idUsuario, idVuelo, clase, cantidadPasajeros) 
            VALUES (%s, %s, %s, %s)
            """
            valores = (idUsuario, idVuelo, clase, cantidadPasajeros)
            cursor.execute(query, valores)
            conexion.commit()
            idReserva = cursor.lastrowid
            cursor.close()
            return True, "Reserva creada exitosamente", idReserva
        except Error as e:
            print(f"Error al insertar reserva: {e}")
            return False, f"Error: {e}", None

    def eliminarReserva(self, idReserva):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            
            # Primero eliminar pasajeros asociados
            query = "DELETE FROM pasajeros WHERE idReserva = %s"
            cursor.execute(query, (idReserva,))
            
            # Luego eliminar la reserva
            query = "DELETE FROM reservas WHERE idReserva = %s"
            cursor.execute(query, (idReserva,))
            
            conexion.commit()
            cursor.close()
            return True, "Reserva eliminada exitosamente"
        except Error as e:
            print(f"Error al eliminar reserva: {e}")
            return False, f"Error: {e}"

    def listarPasajerosPorReserva(self, idReserva):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM pasajeros WHERE idReserva = %s"
            cursor.execute(query, (idReserva,))
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al listar pasajeros: {e}")
            return []

    def insertarPasajero(self, idReserva, nombreCompleto, documentoIdentidad):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = "INSERT INTO pasajeros(idReserva, nombreCompleto, documentoIdentidad) VALUES (%s, %s, %s)"
            cursor.execute(query, (idReserva, nombreCompleto, documentoIdentidad))
            conexion.commit()
            cursor.close()
            return True, "Pasajero agregado exitosamente"
        except Error as e:
            print(f"Error al insertar pasajero: {e}")
            return False, f"Error: {e}"

    def obtenerEstadisticasReservas(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            
            # Reservas por clase
            query = "SELECT clase, COUNT(*) as cantidad FROM reservas GROUP BY clase"
            cursor.execute(query)
            por_clase = cursor.fetchall()
            
            # Total de reservas
            query = "SELECT COUNT(*) as total FROM reservas"
            cursor.execute(query)
            total = cursor.fetchone()
            
            # Reservas por mes
            query = """
            SELECT DATE_FORMAT(fechaReserva, '%Y-%m') as mes, COUNT(*) as cantidad 
            FROM reservas 
            GROUP BY DATE_FORMAT(fechaReserva, '%Y-%m')
            ORDER BY mes DESC
            LIMIT 6
            """
            cursor.execute(query)
            por_mes = cursor.fetchall()
            
            cursor.close()
            
            return {
                'por_clase': por_clase,
                'total': total['total'],
                'por_mes': por_mes
            }
        except Error as e:
            print(f"Error al obtener estadísticas: {e}")
            return {}

    def calcularMontoReserva(self, idReserva):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = """
            SELECT r.cantidadPasajeros, r.clase, v.precio
            FROM reservas r
            JOIN vuelos v ON r.idVuelo = v.idVuelo
            WHERE r.idReserva = %s
            """
            cursor.execute(query, (idReserva,))
            resultado = cursor.fetchone()
            cursor.close()
            
            if resultado:
                precio_base = float(resultado['precio'])
                cantidad = resultado['cantidadPasajeros']
                multiplicador = 1.5 if resultado['clase'] == 'Ejecutiva' else 1.0
                monto_total = precio_base * cantidad * multiplicador
                return monto_total
            return 0
        except Error as e:
            print(f"Error al calcular monto: {e}")
            return 0
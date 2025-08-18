from modelo.conexionBD import ConexionBD
from mysql.connector import Error
from datetime import datetime, date

class VuelosModel:
    def __init__(self):
        self.db = ConexionBD()

    def listarVuelos(self, estado=None):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            
            if estado:
                query = "SELECT * FROM vuelos WHERE estado = %s ORDER BY fechaSalida, horaSalida"
                cursor.execute(query, (estado,))
            else:
                query = "SELECT * FROM vuelos ORDER BY fechaSalida, horaSalida"
                cursor.execute(query)
            
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al listar vuelos: {e}")
            return []

    def buscarVuelosPorRuta(self, origen, destino, fechaSalida=None):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            
            if fechaSalida:
                query = """
                SELECT * FROM vuelos 
                WHERE origen = %s AND destino = %s AND fechaSalida = %s AND estado = 'Programado'
                ORDER BY horaSalida
                """
                cursor.execute(query, (origen, destino, fechaSalida))
            else:
                query = """
                SELECT * FROM vuelos 
                WHERE origen = %s AND destino = %s AND estado = 'Programado'
                ORDER BY fechaSalida, horaSalida
                """
                cursor.execute(query, (origen, destino))
            
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al buscar vuelos: {e}")
            return []

    def buscarVueloPorId(self, idVuelo):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM vuelos WHERE idVuelo = %s"
            cursor.execute(query, (idVuelo,))
            resultado = cursor.fetchone()
            cursor.close()
            return resultado
        except Error as e:
            print(f"Error al buscar vuelo: {e}")
            return None

    def insertarVuelo(self, numeroVuelo, origen, destino, fechaSalida, horaSalida, duracion, aerolinea, precio):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = """
            INSERT INTO vuelos(numeroVuelo, origen, destino, fechaSalida, horaSalida, duracion, aerolinea, precio, estado) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'Programado')
            """
            valores = (numeroVuelo, origen, destino, fechaSalida, horaSalida, duracion, aerolinea, precio)
            cursor.execute(query, valores)
            conexion.commit()
            cursor.close()
            return True, "Vuelo registrado exitosamente"
        except Error as e:
            print(f"Error al insertar vuelo: {e}")
            return False, f"Error: {e}"

    def actualizarEstadoVuelo(self, idVuelo, estado):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = "UPDATE vuelos SET estado = %s WHERE idVuelo = %s"
            cursor.execute(query, (estado, idVuelo))
            conexion.commit()
            cursor.close()
            return True, f"Estado del vuelo actualizado a {estado}"
        except Error as e:
            print(f"Error al actualizar estado: {e}")
            return False, f"Error: {e}"

    def obtenerCiudades(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = "SELECT DISTINCT origen FROM vuelos UNION SELECT DISTINCT destino FROM vuelos ORDER BY origen"
            cursor.execute(query)
            resultados = cursor.fetchall()
            cursor.close()
            return [ciudad[0] for ciudad in resultados]
        except Error as e:
            print(f"Error al obtener ciudades: {e}")
            return []

    def obtenerAerolineas(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor()
            query = "SELECT DISTINCT aerolinea FROM vuelos ORDER BY aerolinea"
            cursor.execute(query)
            resultados = cursor.fetchall()
            cursor.close()
            return [aerolinea[0] for aerolinea in resultados]
        except Error as e:
            print(f"Error al obtener aerolíneas: {e}")
            return []

    def contarVuelosPorEstado(self):
        try:
            conexion = self.db.obtenerConexion()
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT estado, COUNT(*) as cantidad FROM vuelos GROUP BY estado"
            cursor.execute(query)
            resultados = cursor.fetchall()
            cursor.close()
            return resultados
        except Error as e:
            print(f"Error al contar vuelos: {e}")
            return []
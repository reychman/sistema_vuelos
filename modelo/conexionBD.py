import mysql.connector
from mysql.connector import Error
import sys

class ConexionBD:
    _instance = None
    _connection = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConexionBD, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._connection is None:
            self.conectar()
    
    def conectar(self):
        try:
            # Configuración de conexión más robusta
            config = {
                'host': 'localhost',
                'port': 3309,  # Puerto separado, como prefieres
                'user': 'root',
                'password': '',
                'database': 'sistemavuelos',
                'charset': 'utf8mb4',
                'collation': 'utf8mb4_unicode_ci',
                'autocommit': True,
                'use_unicode': True,
                'raise_on_warnings': False,  # Evita warnings innecesarios
                'sql_mode': 'TRADITIONAL',
                'time_zone': '+00:00'
            }
            
            self._connection = mysql.connector.connect(**config)

            if self._connection.is_connected():
                print("✅ Conexión exitosa a la base de datos")
                # Verificar que las tablas existan
                cursor = self._connection.cursor()
                cursor.execute("SHOW TABLES")
                tablas = cursor.fetchall()
                print(f"📋 Tablas encontradas: {len(tablas)}")
                
                # Mostrar las tablas encontradas para debug
                if tablas:
                    tabla_names = [tabla[0] for tabla in tablas]
                    print(f"📚 Tablas: {', '.join(tabla_names)}")
                
                cursor.close()
                return True

        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")
            print("💡 Verifica que:")
            print("   - MySQL esté ejecutándose en puerto 3306")
            print("   - La base de datos 'sistemavuelos' exista")
            print("   - Las credenciales sean correctas")
            print("   - El servicio MySQL esté iniciado")
            return False
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
            return False

    def obtenerConexion(self):
        try:
            if self._connection is None or not self._connection.is_connected():
                print("🔄 Reconectando a la base de datos...")
                if not self.conectar():
                    return None
            return self._connection
        except Exception as e:
            print(f"Error al obtener conexión: {e}")
            return None

    def cerrarConexion(self):
        try:
            if self._connection and self._connection.is_connected():
                self._connection.close()
                self._connection = None
                print("🔒 Conexión cerrada")
        except Exception as e:
            print(f"Error al cerrar conexión: {e}")
            
    def verificarConexion(self):
        try:
            if self._connection and self._connection.is_connected():
                self._connection.ping(reconnect=True, attempts=3, delay=1)
                return True
            else:
                return self.conectar()
        except Exception as e:
            print(f"Error al verificar conexión: {e}")
            return self.conectar()

    def ejecutarConsulta(self, query, parametros=None):
        """Método auxiliar para ejecutar consultas de forma segura"""
        cursor = None
        try:
            conexion = self.obtenerConexion()
            if not conexion:
                print("❌ No se pudo obtener conexión a la base de datos")
                return None
                
            cursor = conexion.cursor(dictionary=True)
            
            if parametros:
                cursor.execute(query, parametros)
            else:
                cursor.execute(query)
            
            # Si es una consulta SELECT
            if query.strip().upper().startswith('SELECT'):
                resultado = cursor.fetchall()
                print(f"✅ Consulta SELECT ejecutada: {len(resultado)} registros obtenidos")
            else:
                # Para INSERT, UPDATE, DELETE
                resultado = cursor.rowcount
                conexion.commit()
                print(f"✅ Consulta ejecutada: {resultado} filas afectadas")
            
            return resultado
            
        except Error as e:
            print(f"❌ Error ejecutando consulta: {e}")
            print(f"Query: {query}")
            if parametros:
                print(f"Parámetros: {parametros}")
            return None
        except Exception as e:
            print(f"❌ Error inesperado ejecutando consulta: {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def probarConexion(self):
        """Método para probar la conexión manualmente"""
        print("🔍 Probando conexión a la base de datos...")
        try:
            conexion = self.obtenerConexion()
            if conexion:
                cursor = conexion.cursor()
                cursor.execute("SELECT 1")
                resultado = cursor.fetchone()
                cursor.close()
                if resultado:
                    print("✅ Prueba de conexión exitosa")
                    return True
            print("❌ Prueba de conexión fallida")
            return False
        except Exception as e:
            print(f"❌ Error en prueba de conexión: {e}")
            return False
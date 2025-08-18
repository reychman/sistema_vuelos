import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Agregar esta importación para verificar la conexión
from modelo.conexionBD import ConexionBD

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QComboBox, QDateEdit, QTimeEdit, QSpinBox
from PyQt5.QtCore import QDate, QTimer
from PyQt5.uic import loadUi
from controlador.usuariosController import UsuariosController
from controlador.vuelosController import VuelosController
from controlador.reservasController import ReservasController

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Verificar conexión a la base de datos antes de continuar
        print("🔍 Verificando conexión a la base de datos...")
        db = ConexionBD()
        if not db.probarConexion():
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Critical)
            msgBox.setWindowTitle("Error de Conexión")
            msgBox.setText("No se pudo conectar a la base de datos.\n\nVerifica que MySQL esté ejecutándose y la base de datos 'sistemavuelos' exista.")
            msgBox.exec_()
            sys.exit(1)
        
        # Cargar la interfaz desde el archivo .ui
        ui_path = os.path.join(os.path.dirname(__file__), 'vista', 'sistemaVuelos.ui')
        try:
            loadUi(ui_path, self)
        except Exception as e:
            print(f"Error cargando archivo UI: {e}")
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Critical)
            msgBox.setWindowTitle("Error de Interfaz")
            msgBox.setText(f"No se pudo cargar la interfaz:\n{e}")
            msgBox.exec_()
            sys.exit(1)
        
        # Configurar ventana
        self.setWindowTitle("Sistema de Gestión de Vuelos")
        self.setMinimumSize(1000, 700)

        # Instancias de los controladores
        try:
            self.usuariosController = UsuariosController()
            self.vuelosController = VuelosController()
            self.reservasController = ReservasController()
        except Exception as e:
            print(f"Error inicializando controladores: {e}")
            self.mostrarMensaje("Error", f"Error al inicializar controladores: {e}", "error")

        # Configurar componentes
        self.configurarComponentes()
        
        # Conectar señales
        self.conectarSeñales()
        
        # Cargar datos iniciales
        self.cargarDatosIniciales()
        
        # Actualizar estadísticas
        self.actualizarEstadisticas()

    # ... resto del código igual que tienes ...
    
    def configurarComponentes(self):
        """Configura los componentes de la interfaz"""
        # Configurar fecha actual en el componente de búsqueda
        if hasattr(self, 'dateBusqueda'):
            self.dateBusqueda.setDate(QDate.currentDate())
        
        # Cargar ciudades en combos de búsqueda
        self.cargarCiudades()

    def conectarSeñales(self):
        """Conecta las señales de los botones con sus funciones"""
        try:
            # Botones de la pestaña de inicio
            if hasattr(self, 'btnNuevoUsuario'):
                self.btnNuevoUsuario.clicked.connect(self.abrirDialogoUsuario)
            if hasattr(self, 'btnNuevoVuelo'):
                self.btnNuevoVuelo.clicked.connect(self.abrirDialogoVuelo)
            if hasattr(self, 'btnNuevaReserva'):
                self.btnNuevaReserva.clicked.connect(self.abrirDialogoReserva)
            if hasattr(self, 'btnBuscarVuelos'):
                self.btnBuscarVuelos.clicked.connect(lambda: self.tabWidget.setCurrentIndex(4))

            # Botones de usuarios
            if hasattr(self, 'btnAgregarUsuario'):
                self.btnAgregarUsuario.clicked.connect(self.abrirDialogoUsuario)
            if hasattr(self, 'btnEditarUsuario'):
                self.btnEditarUsuario.clicked.connect(self.editarUsuario)
            if hasattr(self, 'btnEliminarUsuario'):
                self.btnEliminarUsuario.clicked.connect(self.eliminarUsuario)

            # Botones de vuelos
            if hasattr(self, 'btnAgregarVuelo'):
                self.btnAgregarVuelo.clicked.connect(self.abrirDialogoVuelo)
            if hasattr(self, 'btnEditarVuelo'):
                self.btnEditarVuelo.clicked.connect(self.editarVuelo)
            if hasattr(self, 'btnCambiarEstado'):
                self.btnCambiarEstado.clicked.connect(self.cambiarEstadoVuelo)

            # Botones de reservas
            if hasattr(self, 'btnNuevaReservaTB'):
                self.btnNuevaReservaTB.clicked.connect(self.abrirDialogoReserva)
            if hasattr(self, 'btnVerDetalle'):
                self.btnVerDetalle.clicked.connect(self.verDetalleReserva)
            if hasattr(self, 'btnCancelarReserva'):
                self.btnCancelarReserva.clicked.connect(self.cancelarReserva)

            # Botones de búsqueda
            if hasattr(self, 'btnBuscar'):
                self.btnBuscar.clicked.connect(self.buscarVuelos)

            # Filtros
            if hasattr(self, 'comboFiltroEstado'):
                self.comboFiltroEstado.currentTextChanged.connect(self.filtrarVuelosPorEstado)

        except Exception as e:
            print(f"Error al conectar señales: {e}")

    def cargarDatosIniciales(self):
        """Carga los datos iniciales en las tablas"""
        try:
            self.cargarUsuarios()
            self.cargarVuelos()
            self.cargarReservas()
        except Exception as e:
            self.mostrarMensaje("Error", f"Error al cargar datos iniciales: {e}", "error")

    def cargarUsuarios(self):
        """Carga usuarios en la tabla"""
        try:
            usuarios = self.usuariosController.obtenerUsuarios()
            if hasattr(self, 'tablaUsuarios'):
                self.tablaUsuarios.setRowCount(len(usuarios))
                
                for fila, usuario in enumerate(usuarios):
                    self.tablaUsuarios.setItem(fila, 0, QTableWidgetItem(str(usuario['idUsuario'])))
                    self.tablaUsuarios.setItem(fila, 1, QTableWidgetItem(usuario['nombreCompleto']))
                    self.tablaUsuarios.setItem(fila, 2, QTableWidgetItem(usuario['documentoIdentidad']))
                    self.tablaUsuarios.setItem(fila, 3, QTableWidgetItem(usuario['correoElectronico']))
                    self.tablaUsuarios.setItem(fila, 4, QTableWidgetItem(usuario.get('telefono', '')))
                    self.tablaUsuarios.setItem(fila, 5, QTableWidgetItem(usuario['tipoUsuario']))
        except Exception as e:
            print(f"Error al cargar usuarios: {e}")

    def cargarVuelos(self):
        """Carga vuelos en la tabla"""
        try:
            vuelos = self.vuelosController.obtenerVuelos()
            if hasattr(self, 'tablaVuelos'):
                self.tablaVuelos.setRowCount(len(vuelos))
                
                for fila, vuelo in enumerate(vuelos):
                    self.tablaVuelos.setItem(fila, 0, QTableWidgetItem(str(vuelo['idVuelo'])))
                    self.tablaVuelos.setItem(fila, 1, QTableWidgetItem(vuelo['numeroVuelo']))
                    self.tablaVuelos.setItem(fila, 2, QTableWidgetItem(vuelo['origen']))
                    self.tablaVuelos.setItem(fila, 3, QTableWidgetItem(vuelo['destino']))
                    self.tablaVuelos.setItem(fila, 4, QTableWidgetItem(str(vuelo['fechaSalida'])))
                    self.tablaVuelos.setItem(fila, 5, QTableWidgetItem(str(vuelo['horaSalida'])))
                    self.tablaVuelos.setItem(fila, 6, QTableWidgetItem(str(vuelo['duracion'])))
                    self.tablaVuelos.setItem(fila, 7, QTableWidgetItem(vuelo['aerolinea']))
                    self.tablaVuelos.setItem(fila, 8, QTableWidgetItem(f"${vuelo['precio']:.2f}"))
                    self.tablaVuelos.setItem(fila, 9, QTableWidgetItem(vuelo['estado']))
        except Exception as e:
            print(f"Error al cargar vuelos: {e}")

    def cargarReservas(self):
        """Carga reservas en la tabla"""
        try:
            reservas = self.reservasController.obtenerReservas()
            if hasattr(self, 'tablaReservas'):
                self.tablaReservas.setRowCount(len(reservas))
                
                for fila, reserva in enumerate(reservas):
                    monto = self.reservasController.calcularCostoReserva(reserva['idReserva'])
                    ruta = f"{reserva['origen']} → {reserva['destino']}"
                    
                    self.tablaReservas.setItem(fila, 0, QTableWidgetItem(str(reserva['idReserva'])))
                    self.tablaReservas.setItem(fila, 1, QTableWidgetItem(reserva['nombreUsuario']))
                    self.tablaReservas.setItem(fila, 2, QTableWidgetItem(reserva['numeroVuelo']))
                    self.tablaReservas.setItem(fila, 3, QTableWidgetItem(ruta))
                    self.tablaReservas.setItem(fila, 4, QTableWidgetItem(str(reserva['fechaSalida'])))
                    self.tablaReservas.setItem(fila, 5, QTableWidgetItem(str(reserva['fechaReserva'])[:16]))
                    self.tablaReservas.setItem(fila, 6, QTableWidgetItem(reserva['clase']))
                    self.tablaReservas.setItem(fila, 7, QTableWidgetItem(str(reserva['cantidadPasajeros'])))
                    self.tablaReservas.setItem(fila, 8, QTableWidgetItem(f"${monto:.2f}"))
        except Exception as e:
            print(f"Error al cargar reservas: {e}")

    def cargarCiudades(self):
        """Carga las ciudades disponibles en los combos"""
        try:
            ciudades = self.vuelosController.obtenerCiudadesDisponibles()
            if hasattr(self, 'comboOrigen') and hasattr(self, 'comboDestino'):
                self.comboOrigen.clear()
                self.comboDestino.clear()
                self.comboOrigen.addItems(['Seleccionar...'] + ciudades)
                self.comboDestino.addItems(['Seleccionar...'] + ciudades)
        except Exception as e:
            print(f"Error al cargar ciudades: {e}")

    def actualizarEstadisticas(self):
        """Actualiza las estadísticas en el dashboard"""
        try:
            usuarios = self.usuariosController.obtenerUsuarios()
            vuelos = self.vuelosController.obtenerVuelos()
            reservas = self.reservasController.obtenerReservas()

            if hasattr(self, 'valorUsuarios'):
                self.valorUsuarios.setText(str(len(usuarios)))
            if hasattr(self, 'valorVuelos'):
                self.valorVuelos.setText(str(len(vuelos)))
            if hasattr(self, 'valorReservas'):
                self.valorReservas.setText(str(len(reservas)))
        except Exception as e:
            print(f"Error al actualizar estadísticas: {e}")

    def filtrarVuelosPorEstado(self, estado):
        """Filtra vuelos por estado"""
        try:
            if estado == "Todos":
                self.cargarVuelos()
            else:
                vuelos = self.vuelosController.obtenerVuelos(estado)
                if hasattr(self, 'tablaVuelos'):
                    self.tablaVuelos.setRowCount(len(vuelos))
                    
                    for fila, vuelo in enumerate(vuelos):
                        self.tablaVuelos.setItem(fila, 0, QTableWidgetItem(str(vuelo['idVuelo'])))
                        self.tablaVuelos.setItem(fila, 1, QTableWidgetItem(vuelo['numeroVuelo']))
                        self.tablaVuelos.setItem(fila, 2, QTableWidgetItem(vuelo['origen']))
                        self.tablaVuelos.setItem(fila, 3, QTableWidgetItem(vuelo['destino']))
                        self.tablaVuelos.setItem(fila, 4, QTableWidgetItem(str(vuelo['fechaSalida'])))
                        self.tablaVuelos.setItem(fila, 5, QTableWidgetItem(str(vuelo['horaSalida'])))
                        self.tablaVuelos.setItem(fila, 6, QTableWidgetItem(str(vuelo['duracion'])))
                        self.tablaVuelos.setItem(fila, 7, QTableWidgetItem(vuelo['aerolinea']))
                        self.tablaVuelos.setItem(fila, 8, QTableWidgetItem(f"${vuelo['precio']:.2f}"))
                        self.tablaVuelos.setItem(fila, 9, QTableWidgetItem(vuelo['estado']))
        except Exception as e:
            print(f"Error al filtrar vuelos: {e}")

    def buscarVuelos(self):
        """Busca vuelos según los criterios"""
        try:
            if not hasattr(self, 'comboOrigen') or not hasattr(self, 'comboDestino'):
                return
                
            origen = self.comboOrigen.currentText()
            destino = self.comboDestino.currentText()
            fecha = self.dateBusqueda.date().toString('yyyy-MM-dd')

            if origen == "Seleccionar..." or destino == "Seleccionar...":
                self.mostrarMensaje("Advertencia", "Debe seleccionar origen y destino", "warning")
                return

            vuelos = self.vuelosController.buscarVuelosRuta(origen, destino, fecha)
            
            if hasattr(self, 'tablaResultados'):
                self.tablaResultados.setRowCount(len(vuelos))
                
                for fila, vuelo in enumerate(vuelos):
                    self.tablaResultados.setItem(fila, 0, QTableWidgetItem(vuelo['numeroVuelo']))
                    self.tablaResultados.setItem(fila, 1, QTableWidgetItem(vuelo['origen']))
                    self.tablaResultados.setItem(fila, 2, QTableWidgetItem(vuelo['destino']))
                    self.tablaResultados.setItem(fila, 3, QTableWidgetItem(str(vuelo['fechaSalida'])))
                    self.tablaResultados.setItem(fila, 4, QTableWidgetItem(str(vuelo['horaSalida'])))
                    self.tablaResultados.setItem(fila, 5, QTableWidgetItem(str(vuelo['duracion'])))
                    self.tablaResultados.setItem(fila, 6, QTableWidgetItem(vuelo['aerolinea']))
                    self.tablaResultados.setItem(fila, 7, QTableWidgetItem(f"${vuelo['precio']:.2f}"))
                    
                    # Botón de reservar
                    btnReservar = QPushButton("Reservar")
                    btnReservar.clicked.connect(lambda checked, v=vuelo: self.reservarVuelo(v))
                    self.tablaResultados.setCellWidget(fila, 8, btnReservar)

            self.mostrarMensaje("Información", f"Se encontraron {len(vuelos)} vuelos", "info")

        except Exception as e:
            self.mostrarMensaje("Error", f"Error al buscar vuelos: {e}", "error")

    def reservarVuelo(self, vuelo):
        """Inicia el proceso de reserva para un vuelo específico"""
        self.abrirDialogoReserva(vuelo)

    # Métodos de diálogos (funciones básicas por ahora)
    def abrirDialogoUsuario(self):
        self.mostrarMensaje("Info", "Función de agregar usuario en desarrollo", "info")

    def abrirDialogoVuelo(self):
        self.mostrarMensaje("Info", "Función de agregar vuelo en desarrollo", "info")

    def abrirDialogoReserva(self, vuelo=None):
        mensaje = "Función de agregar reserva en desarrollo"
        if vuelo:
            mensaje += f"\nVuelo seleccionado: {vuelo['numeroVuelo']}"
        self.mostrarMensaje("Info", mensaje, "info")

    def editarUsuario(self):
        self.mostrarMensaje("Info", "Función de editar usuario en desarrollo", "info")

    def eliminarUsuario(self):
        self.mostrarMensaje("Info", "Función de eliminar usuario en desarrollo", "info")

    def editarVuelo(self):
        self.mostrarMensaje("Info", "Función de editar vuelo en desarrollo", "info")

    def cambiarEstadoVuelo(self):
        self.mostrarMensaje("Info", "Función de cambiar estado en desarrollo", "info")

    def verDetalleReserva(self):
        self.mostrarMensaje("Info", "Función de ver detalle en desarrollo", "info")

    def cancelarReserva(self):
        self.mostrarMensaje("Info", "Función de cancelar reserva en desarrollo", "info")

    def mostrarMensaje(self, titulo, mensaje, tipo="info"):
        """Muestra un mensaje al usuario"""
        msgBox = QMessageBox()
        msgBox.setWindowTitle(titulo)
        msgBox.setText(mensaje)
        
        if tipo == "error":
            msgBox.setIcon(QMessageBox.Critical)
        elif tipo == "warning":
            msgBox.setIcon(QMessageBox.Warning)
        else:
            msgBox.setIcon(QMessageBox.Information)
            
        msgBox.exec_()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    try:
        print("🚀 Iniciando Sistema de Gestión de Vuelos...")
        ventana = VentanaPrincipal()
        ventana.show()
        print("✅ Aplicación iniciada correctamente")
        sys.exit(app.exec_())
    except Exception as e:
        print(f"❌ Error al iniciar la aplicación: {e}")
        import traceback
        traceback.print_exc()
        
        # Mostrar error en ventana si es posible
        try:
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Critical)
            msgBox.setWindowTitle("Error Fatal")
            msgBox.setText(f"Error al iniciar la aplicación:\n\n{str(e)}")
            msgBox.exec_()
        except:
            pass
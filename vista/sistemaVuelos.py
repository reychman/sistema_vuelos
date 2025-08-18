# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setMinimumSize(QtCore.QSize(1000, 700))
        
        # Configurar icono y estilo
        MainWindow.setWindowIcon(QtGui.QIcon())
        MainWindow.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QTabWidget::pane {
                border: 1px solid #c0c0c0;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                padding: 8px 16px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #4CAF50;
                color: white;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QLineEdit, QComboBox, QDateEdit, QTimeEdit, QTextEdit {
                padding: 6px;
                border: 2px solid #ddd;
                border-radius: 4px;
            }
            QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QTimeEdit:focus {
                border-color: #4CAF50;
            }
            QTableWidget {
                gridline-color: #ddd;
                background-color: white;
                alternate-background-color: #f9f9f9;
            }
            QHeaderView::section {
                background-color: #4CAF50;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
            }
        """)
        
        # Widget central y layout principal
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Layout principal
        self.layout_principal = QtWidgets.QVBoxLayout(self.centralwidget)
        self.layout_principal.setContentsMargins(10, 10, 10, 10)
        
        # Barra de título
        self.frame_titulo = QtWidgets.QFrame()
        self.frame_titulo.setFrameStyle(QtWidgets.QFrame.StyledPanel)
        self.frame_titulo.setStyleSheet("""
            QFrame {
                background-color: #2E7D32;
                color: white;
                border-radius: 8px;
                margin-bottom: 10px;
            }
        """)
        self.frame_titulo.setMaximumHeight(80)
        
        self.layout_titulo = QtWidgets.QHBoxLayout(self.frame_titulo)
        
        self.label_titulo = QtWidgets.QLabel("✈️ SISTEMA DE GESTIÓN DE VUELOS")
        self.label_titulo.setStyleSheet("""
            color: white;
            font-size: 24px;
            font-weight: bold;
            padding: 15px;
        """)
        self.label_titulo.setAlignment(Qt.AlignCenter)
        
        self.layout_titulo.addWidget(self.label_titulo)
        self.layout_principal.addWidget(self.frame_titulo)
        
        # Pestañas principales
        self.tab_widget = QtWidgets.QTabWidget()
        self.tab_widget.setObjectName("tab_widget")
        
        # TAB 1: INICIO/DASHBOARD
        self.tab_inicio = QtWidgets.QWidget()
        self.tab_inicio.setObjectName("tab_inicio")
        self.setupTabInicio()
        self.tab_widget.addTab(self.tab_inicio, "🏠 Inicio")
        
        # TAB 2: USUARIOS
        self.tab_usuarios = QtWidgets.QWidget()
        self.tab_usuarios.setObjectName("tab_usuarios")
        self.setupTabUsuarios()
        self.tab_widget.addTab(self.tab_usuarios, "👥 Usuarios")
        
        # TAB 3: VUELOS
        self.tab_vuelos = QtWidgets.QWidget()
        self.tab_vuelos.setObjectName("tab_vuelos")
        self.setupTabVuelos()
        self.tab_widget.addTab(self.tab_vuelos, "✈️ Vuelos")
        
        # TAB 4: RESERVAS
        self.tab_reservas = QtWidgets.QWidget()
        self.tab_reservas.setObjectName("tab_reservas")
        self.setupTabReservas()
        self.tab_widget.addTab(self.tab_reservas, "📋 Reservas")
        
        # TAB 5: BÚSQUEDA
        self.tab_busqueda = QtWidgets.QWidget()
        self.tab_busqueda.setObjectName("tab_busqueda")
        self.setupTabBusqueda()
        self.tab_widget.addTab(self.tab_busqueda, "🔍 Búsqueda")
        
        self.layout_principal.addWidget(self.tab_widget)
        
        MainWindow.setCentralWidget(self.centralwidget)
        
        # Barra de menú
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1200, 26))
        self.menubar.setObjectName("menubar")
        
        # Menús
        self.menu_archivo = self.menubar.addMenu("Archivo")
        self.menu_herramientas = self.menubar.addMenu("Herramientas")
        self.menu_ayuda = self.menubar.addMenu("Ayuda")
        
        MainWindow.setMenuBar(self.menubar)
        
        # Barra de estado
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        self.statusbar.showMessage("Sistema de Vuelos - Listo")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def setupTabInicio(self):
        layout = QtWidgets.QVBoxLayout(self.tab_inicio)
        layout.setSpacing(20)
        
        # Widget de bienvenida
        frame_bienvenida = QtWidgets.QFrame()
        frame_bienvenida.setFrameStyle(QtWidgets.QFrame.StyledPanel)
        frame_bienvenida.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #4CAF50, stop:1 #81C784);
                color: white;
                border-radius: 12px;
                margin: 10px;
            }
        """)
        frame_bienvenida.setMaximumHeight(120)
        
        layout_bienvenida = QtWidgets.QVBoxLayout(frame_bienvenida)
        
        label_bienvenida = QtWidgets.QLabel("¡Bienvenido al Sistema de Gestión de Vuelos!")
        label_bienvenida.setStyleSheet("font-size: 20px; font-weight: bold; color: white;")
        label_bienvenida.setAlignment(Qt.AlignCenter)
        
        label_descripcion = QtWidgets.QLabel("Gestiona usuarios, vuelos y reservas de manera eficiente")
        label_descripcion.setStyleSheet("font-size: 14px; color: white;")
        label_descripcion.setAlignment(Qt.AlignCenter)
        
        layout_bienvenida.addWidget(label_bienvenida)
        layout_bienvenida.addWidget(label_descripcion)
        
        layout.addWidget(frame_bienvenida)
        
        # Estadísticas rápidas
        frame_stats = QtWidgets.QFrame()
        layout_stats = QtWidgets.QHBoxLayout(frame_stats)
        
        # Crear tarjetas de estadísticas
        self.card_usuarios = self.crearTarjetaEstadistica("👥", "Usuarios", "0", "#2196F3")
        self.card_vuelos = self.crearTarjetaEstadistica("✈️", "Vuelos", "0", "#FF9800")
        self.card_reservas = self.crearTarjetaEstadistica("📋", "Reservas", "0", "#9C27B0")
        
        layout_stats.addWidget(self.card_usuarios)
        layout_stats.addWidget(self.card_vuelos)
        layout_stats.addWidget(self.card_reservas)
        
        layout.addWidget(frame_stats)
        
        # Acciones rápidas
        frame_acciones = QtWidgets.QGroupBox("Acciones Rápidas")
        layout_acciones = QtWidgets.QGridLayout(frame_acciones)
        
        self.btn_nuevo_usuario = QtWidgets.QPushButton("👤 Nuevo Usuario")
        self.btn_nuevo_vuelo = QtWidgets.QPushButton("✈️ Nuevo Vuelo")
        self.btn_nueva_reserva = QtWidgets.QPushButton("📋 Nueva Reserva")
        self.btn_buscar_vuelos = QtWidgets.QPushButton("🔍 Buscar Vuelos")
        
        layout_acciones.addWidget(self.btn_nuevo_usuario, 0, 0)
        layout_acciones.addWidget(self.btn_nuevo_vuelo, 0, 1)
        layout_acciones.addWidget(self.btn_nueva_reserva, 1, 0)
        layout_acciones.addWidget(self.btn_buscar_vuelos, 1, 1)
        
        layout.addWidget(frame_acciones)
        
        layout.addStretch()

    def setupTabUsuarios(self):
        layout = QtWidgets.QVBoxLayout(self.tab_usuarios)
        
        # Toolbar
        toolbar_usuarios = QtWidgets.QHBoxLayout()
        
        self.btn_agregar_usuario = QtWidgets.QPushButton("➕ Agregar Usuario")
        self.btn_editar_usuario = QtWidgets.QPushButton("✏️ Editar")
        self.btn_eliminar_usuario = QtWidgets.QPushButton("🗑️ Eliminar")
        self.btn_eliminar_usuario.setStyleSheet("background-color: #f44336;")
        
        self.line_buscar_usuario = QtWidgets.QLineEdit()
        self.line_buscar_usuario.setPlaceholderText("Buscar usuario...")
        
        toolbar_usuarios.addWidget(self.btn_agregar_usuario)
        toolbar_usuarios.addWidget(self.btn_editar_usuario)
        toolbar_usuarios.addWidget(self.btn_eliminar_usuario)
        toolbar_usuarios.addStretch()
        toolbar_usuarios.addWidget(QtWidgets.QLabel("Buscar:"))
        toolbar_usuarios.addWidget(self.line_buscar_usuario)
        
        layout.addLayout(toolbar_usuarios)
        
        # Tabla de usuarios
        self.tabla_usuarios = QtWidgets.QTableWidget()
        self.tabla_usuarios.setColumnCount(6)
        self.tabla_usuarios.setHorizontalHeaderLabels([
            "ID", "Nombre Completo", "Documento", "Correo", "Teléfono", "Tipo"
        ])
        
        # Configurar tabla
        header = self.tabla_usuarios.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(3, QtWidgets.QHeaderView.Stretch)
        
        self.tabla_usuarios.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabla_usuarios.setAlternatingRowColors(True)
        
        layout.addWidget(self.tabla_usuarios)

    def setupTabVuelos(self):
        layout = QtWidgets.QVBoxLayout(self.tab_vuelos)
        
        # Toolbar
        toolbar_vuelos = QtWidgets.QHBoxLayout()
        
        self.btn_agregar_vuelo = QtWidgets.QPushButton("➕ Agregar Vuelo")
        self.btn_editar_vuelo = QtWidgets.QPushButton("✏️ Editar")
        self.btn_cambiar_estado = QtWidgets.QPushButton("🔄 Cambiar Estado")
        
        self.combo_filtro_estado = QtWidgets.QComboBox()
        self.combo_filtro_estado.addItems(["Todos", "Programado", "EnVuelo", "Cancelado", "Aterrizado"])
        
        toolbar_vuelos.addWidget(self.btn_agregar_vuelo)
        toolbar_vuelos.addWidget(self.btn_editar_vuelo)
        toolbar_vuelos.addWidget(self.btn_cambiar_estado)
        toolbar_vuelos.addStretch()
        toolbar_vuelos.addWidget(QtWidgets.QLabel("Filtrar por estado:"))
        toolbar_vuelos.addWidget(self.combo_filtro_estado)
        
        layout.addLayout(toolbar_vuelos)
        
        # Tabla de vuelos
        self.tabla_vuelos = QtWidgets.QTableWidget()
        self.tabla_vuelos.setColumnCount(10)
        self.tabla_vuelos.setHorizontalHeaderLabels([
            "ID", "Número", "Origen", "Destino", "Fecha", "Hora", "Duración", "Aerolínea", "Precio", "Estado"
        ])
        
        # Configurar tabla
        header = self.tabla_vuelos.horizontalHeader()
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(3, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(7, QtWidgets.QHeaderView.Stretch)
        
        self.tabla_vuelos.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabla_vuelos.setAlternatingRowColors(True)
        
        layout.addWidget(self.tabla_vuelos)

    def setupTabReservas(self):
        layout = QtWidgets.QVBoxLayout(self.tab_reservas)
        
        # Toolbar
        toolbar_reservas = QtWidgets.QHBoxLayout()
        
        self.btn_nueva_reserva = QtWidgets.QPushButton("➕ Nueva Reserva")
        self.btn_ver_detalle = QtWidgets.QPushButton("👁️ Ver Detalle")
        self.btn_cancelar_reserva = QtWidgets.QPushButton("❌ Cancelar")
        self.btn_cancelar_reserva.setStyleSheet("background-color: #f44336;")
        
        toolbar_reservas.addWidget(self.btn_nueva_reserva)
        toolbar_reservas.addWidget(self.btn_ver_detalle)
        toolbar_reservas.addWidget(self.btn_cancelar_reserva)
        toolbar_reservas.addStretch()
        
        layout.addLayout(toolbar_reservas)
        
        # Tabla de reservas
        self.tabla_reservas = QtWidgets.QTableWidget()
        self.tabla_reservas.setColumnCount(9)
        self.tabla_reservas.setHorizontalHeaderLabels([
            "ID", "Usuario", "Vuelo", "Ruta", "Fecha Vuelo", "Fecha Reserva", "Clase", "Pasajeros", "Monto"
        ])
        
        # Configurar tabla
        header = self.tabla_reservas.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(3, QtWidgets.QHeaderView.Stretch)
        
        self.tabla_reservas.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tabla_reservas.setAlternatingRowColors(True)
        
        layout.addWidget(self.tabla_reservas)

    def setupTabBusqueda(self):
        layout = QtWidgets.QVBoxLayout(self.tab_busqueda)
        
        # Formulario de búsqueda
        frame_busqueda = QtWidgets.QGroupBox("Buscar Vuelos")
        layout_form = QtWidgets.QGridLayout(frame_busqueda)
        
        # Campos de búsqueda
        layout_form.addWidget(QtWidgets.QLabel("Origen:"), 0, 0)
        self.combo_origen = QtWidgets.QComboBox()
        self.combo_origen.setEditable(True)
        layout_form.addWidget(self.combo_origen, 0, 1)
        
        layout_form.addWidget(QtWidgets.QLabel("Destino:"), 0, 2)
        self.combo_destino = QtWidgets.QComboBox()
        self.combo_destino.setEditable(True)
        layout_form.addWidget(self.combo_destino, 0, 3)
        
        layout_form.addWidget(QtWidgets.QLabel("Fecha:"), 1, 0)
        self.date_busqueda = QtWidgets.QDateEdit()
        self.date_busqueda.setDate(QtCore.QDate.currentDate())
        self.date_busqueda.setCalendarPopup(True)
        layout_form.addWidget(self.date_busqueda, 1, 1)
        
        self.btn_buscar = QtWidgets.QPushButton("🔍 Buscar Vuelos")
        layout_form.addWidget(self.btn_buscar, 1, 2, 1, 2)
        
        layout.addWidget(frame_busqueda)
        
        # Resultados
        self.tabla_resultados = QtWidgets.QTableWidget()
        self.tabla_resultados.setColumnCount(9)
        self.tabla_resultados.setHorizontalHeaderLabels([
            "Número", "Origen", "Destino", "Fecha", "Hora", "Duración", "Aerolínea", "Precio", "Reservar"
        ])
        
        header = self.tabla_resultados.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(6, QtWidgets.QHeaderView.Stretch)
        
        self.tabla_resultados.setAlternatingRowColors(True)
        
        layout.addWidget(self.tabla_resultados)

    def crearTarjetaEstadistica(self, icono, titulo, valor, color):
        """Crea una tarjeta de estadística"""
        frame = QtWidgets.QFrame()
        frame.setFrameStyle(QtWidgets.QFrame.StyledPanel)
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                color: white;
                border-radius: 8px;
                margin: 5px;
            }}
        """)
        frame.setMinimumHeight(120)
        
        layout = QtWidgets.QVBoxLayout(frame)
        layout.setAlignment(Qt.AlignCenter)
        
        label_icono = QtWidgets.QLabel(icono)
        label_icono.setStyleSheet("font-size: 32px;")
        label_icono.setAlignment(Qt.AlignCenter)
        
        label_valor = QtWidgets.QLabel(valor)
        label_valor.setStyleSheet("font-size: 24px; font-weight: bold;")
        label_valor.setAlignment(Qt.AlignCenter)
        
        label_titulo = QtWidgets.QLabel(titulo)
        label_titulo.setStyleSheet("font-size: 14px;")
        label_titulo.setAlignment(Qt.AlignCenter)
        
        layout.addWidget(label_icono)
        layout.addWidget(label_valor)
        layout.addWidget(label_titulo)
        
        return frame

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Sistema de Gestión de Vuelos"))